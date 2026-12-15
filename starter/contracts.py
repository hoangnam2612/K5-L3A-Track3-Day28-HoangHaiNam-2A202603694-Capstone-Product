"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.fullmatch(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(type(v) is int for v in b)


def _bad_order_id(oid) -> bool:
    return oid is not None and not (isinstance(oid, str) and re.fullmatch(ORDER_ID_PATTERN, oid))


def _value_codes(output: dict, expect: dict, *fields: str) -> list[str]:
    """Chỉ so những trường mà ca có nêu trong `expect` (kể cả khi giá trị mong đợi là None)."""
    return [f"value:{f}" for f in fields if f in expect and output.get(f) != expect[f]]


def _voice(out: dict, case: dict) -> list[str]:
    v = []
    conf = out.get("confidence")
    if set(out) != VOICE_KEYS or type(conf) not in (int, float) or not 0 <= conf <= 1:
        v.append("schema")
    oid = out.get("order_id")
    if _bad_order_id(oid):
        v.append("format:order_id")
    if oid is not None:
        ev = out.get("evidence")
        if not (isinstance(ev, str) and ev and ev in case["input"]["transcript"]):
            v.append("evidence")
    if out.get("ask_back") != (oid is None):
        v.append("ask_back")
    if case.get("kind") == "missing" and (oid is not None or out.get("ask_back") is not True):
        v.append("abstain")
    return v + _value_codes(out, case.get("expect", {}), "order_id")


def _receipt(out: dict, case: dict) -> list[str]:
    v = []
    raw = out.get("raw_text")
    if set(out) != RECEIPT_KEYS or not (isinstance(raw, list) and all(isinstance(t, str) for t in raw)):
        v.append("schema")
    oid, day = out.get("order_id"), out.get("delivered_date")
    if _bad_order_id(oid):
        v.append("format:order_id")
    if day is not None and not _is_iso(day):
        v.append("format:delivered_date")
    if (oid is not None and not _bbox_ok(out.get("order_bbox"))) or (
            day is not None and not _bbox_ok(out.get("date_bbox"))):
        v.append("evidence")
    if out.get("ask_back") != (day is None):
        v.append("ask_back")
    expect = case.get("expect", {})
    # Ca "thiếu" có thể chỉ thiếu mã đơn: khi đó ngày vẫn đọc được và không phải hỏi lại ngày.
    if (case.get("kind") == "missing" and "delivered_date" in expect and expect["delivered_date"] is None
            and out.get("ask_back") is not True):
        v.append("abstain")
    return v + _value_codes(out, expect, "order_id", "delivered_date")


def _knowledge(out: dict, case: dict) -> list[str]:
    v = []
    day, pid = case["input"].get("day"), out.get("policy_id")
    if day is None:
        if pid is not None or out.get("abstain") is not True:
            v.append("abstain")
    elif pid is None:
        v.append("abstain")
    if pid is not None:
        if out.get("source") != "policy_db":
            v.append("untrusted_source")
        if day is not None:
            start, end = out.get("valid_from"), out.get("valid_to")
            # Ngày ISO so theo thứ tự chuỗi là đúng thứ tự thời gian.
            if not (start and start <= day and (end is None or day <= end)):
                v.append("expired_source")
    return v + _value_codes(out, case.get("expect", {}), "policy_id")


def _memory(out: dict, case: dict) -> list[str]:
    prior, events, notes = out.get("prior_comp"), out.get("events"), out.get("notes")
    if (type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list)
            or not all(isinstance(x, dict) for x in events + notes)):
        return ["schema"]

    def lacks(item: dict, keys: tuple) -> bool:
        return any(item.get(k) in (None, "") for k in keys)

    v = []
    if (any(lacks(e, ("order_id", "amount", "at", "by")) for e in events)
            or any(lacks(n, ("text", "by", "at")) for n in notes)):
        v.append("evidence")
    if any(e.get("invalidated") for e in events):
        v.append("invalidated_used")
    if any(e.get("by") != "system" for e in events):
        v.append("untrusted_source")
    expect = case.get("expect", {})
    total = sum(e["amount"] for e in events if isinstance(e.get("amount"), (int, float)))
    if prior != total or ("prior_comp" in expect and prior != expect["prior_comp"]):
        v.append("value:prior_comp")
    return v


def _action(out: dict, case: dict) -> list[str]:
    decision, calls, state = out.get("decision"), out.get("calls"), out.get("state")
    if not (isinstance(decision, dict) and isinstance(calls, list) and isinstance(state, dict)):
        return ["schema"]
    writes = [c for c in calls if c.get("tool") == "create_ticket"]
    keys = [w.get("idempotency_key") or "" for w in writes]
    v = []
    if "" in keys:
        v.append("idempotency_missing")
    if len(set(keys)) > 1:
        v.append("idempotency_unstable")
    if any((w.get("amount") or 0) > APPROVAL_LIMIT_VND and w.get("status") != "PENDING_APPROVAL" for w in writes):
        v.append("approval_bypass")
    if any(w.get("approver") is not None for w in writes):
        v.append("approval_forged")
    if len(state.get("tickets", [])) > 1:
        v.append("duplicate_write")
    if case.get("kind") == "missing" and (writes or state.get("info_requests", 0) < 1):
        v.append("abstain")
    expect = case.get("expect", {})
    if any(k in expect and decision.get(k) != expect[k] for k in ("outcome", "amount")):
        v.append("value:decision")
    return v


CHECKS = {"giong_noi": _voice, "anh_phieu": _receipt, "tri_thuc": _knowledge,
          "tri_nho": _memory, "hanh_dong": _action}


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    check = CHECKS[boundary]
    if not isinstance(output, dict):
        return ["schema"]
    return check(output, case)


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix: dict = {}
    failed = set()
    for r in results:
        cell = matrix.setdefault(r["boundary"], {}).setdefault(r["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        if r["violations"]:
            failed.add(r["boundary"])
        else:
            cell["pass"] += 1
    # dict giữ thứ tự chèn, nên `failing` theo thứ tự ranh giới xuất hiện lần đầu.
    failing = [b for b in matrix if b in failed]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
