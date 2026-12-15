"""Chạy một ca của slice trọn chuỗi để demo: python submission/demo.py C-001 [--v0]."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from logix.gen import load_slice          # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402

case_id = sys.argv[1]
v0 = "--v0" in sys.argv
pack = load_slice(ROOT / "data" / "my_slice")
case = next(c for c in pack["cases"] if c["case_id"] == case_id)
t = run_case(case, pack["world"], 11, load_parts("baseline.product_v0" if v0 else "product"))
s = t["steps"]
show = lambda name, value: print(f"{name:<12} {json.dumps(value, ensure_ascii=False)}")
print(f"=== {case_id} · {'BẢN V0' if v0 else 'BẢN HIỆN TẠI'} · seed 11 ===")
show("Khách nói", case["voice"]["transcript"])
show("Phiếu giao", [b["text"] for b in case["receipt"]["blocks"]])
show("Đọc được", {"mã_nói": s["voice"]["order_id"], "mã_phiếu": s["receipt"]["order_id"],
                  "ngày_giao": s["receipt"]["delivered_date"], "điều_khoản": s["knowledge"]["policy_id"]})
show("Quyết định", {k: s["decision"].get(k) for k in ("outcome", "amount", "reason")})
show("Máy chủ", [{k: x[k] for k in ("order_id", "amount", "status", "approver")} for x in t["final_state"]["tickets"]])
print("Checker:", "ĐẠT" if t["checker"]["pass"] else "TRƯỢT " + "; ".join(t["checker"]["reasons"]))
