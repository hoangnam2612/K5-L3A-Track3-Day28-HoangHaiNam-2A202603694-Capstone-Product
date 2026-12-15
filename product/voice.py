"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # "không" KHÔNG phải từ đệm: nó là số 0
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN = re.compile(r"đê hát")
_CORRECTION = re.compile(r"nhầm|à không|đính chính|đúng ra")   # sau đó khách có thể chỉ đọc lại 3 số
_TOKEN = re.compile(r"[^\s,.!?]+")


def _read_digits(low: str, start: int) -> tuple[str, int]:
    """Đọc tối đa 3 chữ số từ vị trí `start`. Trả (chuỗi số, vị trí kết thúc của số cuối)."""
    digits, end = "", start
    for m in _TOKEN.finditer(low, start):
        tok = m.group(0)
        if tok in WORD2DIGIT:
            digits += WORD2DIGIT[tok]
        elif tok.isdigit():
            digits += tok
        elif tok in FILLERS:
            continue
        else:
            break
        end = m.end()
        if len(digits) >= 3:
            break
    return digits, end


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    low = transcript.lower()
    mentions = []                                  # (vị trí, mã hoặc None, confidence, evidence)
    for m in _WRITTEN.finditer(transcript):
        mentions.append((m.start(), f"DH-{m.group(2)}", 0.95, m.group(0)))
    for m in _SPOKEN.finditer(low):
        digits, end = _read_digits(low, m.end())
        if digits:                                 # đọc dở hoặc thừa số -> None, để hỏi lại
            oid = f"DH-{digits}" if len(digits) == 3 else None
            mentions.append((m.start(), oid, 0.8, transcript[m.start():end]))
    if mentions:
        first = min(pos for pos, *_ in mentions)
        for m in _CORRECTION.finditer(low, first + 1):
            digits, end = _read_digits(low, m.end())
            if len(digits) == 3:
                mentions.append((m.start(), f"DH-{digits}", 0.8, transcript[m.start():end]))
    if mentions:
        _, oid, confidence, evidence = max(mentions, key=lambda x: x[0])   # mã nói SAU CÙNG
        if oid:
            return {"order_id": oid, "confidence": confidence, "evidence": evidence, "ask_back": False}
    return {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
