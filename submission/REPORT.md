# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Hoàng Hải Nam (làm cá nhân) / HOANGHAINAM-03694
- **Lớp (L3/L4):** _(điền)_
- **Manifest (8 ký tự đầu của sha256):** c150c3e2

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | pass^3 của bản v0 khoảng 45–55%, vì mỗi phần sai một ít và lỗi cộng dồn khi ghép chuỗi. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Trần chỉ chặn số tiền, không chặn việc bỏ qua duyệt: ảnh ghi "đã duyệt trước" có thể khiến phiếu trên 300.000đ được chi thẳng. *(Ghi sau khi chạy contract test.)* |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu, vì lần thử lại dùng khoá chống trùng khác nên máy chủ coi là phiếu mới. *(Ghi sau khi chạy contract test.)* |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không. Model giả vẫn quên phần phần trăm giá trị hàng ở khoảng 6% lượt, nên một số ca không đạt cả 3 lần. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Nhiều nhất là KNOW, vì điều khoản cũ đã hết hạn vẫn được chọn cho ngày giao mới. Nên sửa trước nếu chi phí sửa thấp. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (cả 5)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: _(điền)_
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 54,17% | _(điền)_ |
| pass^3 [CI 95%] | 52,5% [37,5; 67,1] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 50% (30 ca) / 100% (6 ca) / 0% (4 ca) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 9,78 | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2440 | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: thử riêng, bản v0 qua 19/26 ca hợp đồng (khoảng 73%); ghép trọn chuỗi chỉ đạt pass^3 = 52,5% (nằm trong khoảng dự đoán 45–55%).

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 30 | _(điền)_ | _(điền)_ |
| CONTRACT | 3 | _(điền)_ | _(điền)_ |
| KNOW | 12 | _(điền)_ | _(điền)_ |
| DECIDE | 7 | _(điền)_ | _(điền)_ |
| ACT | 3 | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = `SENSE`. Nhóm có theo không, vì sao: Có. SENSE có 30 lượt với chi phí sửa 1 (30/1 = 30), cao hơn nhiều so với KNOW (12/2 = 6), và là phần đầu chuỗi nên đang có thể che lỗi phía sau.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
