# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm HOANGHAINAM-03694

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `c150c3e256b0a556cfa4ab7a60290fa5f3bb3ff3a3cc47176b3a3b8c0c1f088b` (40 ca, seed 11/22/33)
- pass^3 = 92,5% [CI 95% 80,1–97,4], pass@1 = 97,5%
- So có cặp với bản v0: fixed 16, broken 0, McNemar p = 0,00003
- Chi phí trên mỗi lượt đạt 6,03 VND; độ trễ p95 2440 ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: SENSE 0, CONTRACT 0, KNOW 0, DECIDE 3, ACT 0 (120 lượt).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): chọn bản `product/` sau khi sửa vì hơn bản v0 có ý nghĩa thống kê và không ca nào thoái lui. Model là model giả đứng thay cho model C-M2; chưa có bảng C-M2 riêng để đối chiếu.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Model quên phần phần trăm giá trị hàng: 3/120 lượt (C-001, C-028, C-030). Khách bị trả thiếu hoặc bị từ chối sai. Ở C-001, khoản đúng 305.000đ (phải chờ duyệt) thành 35.000đ và được chi ngay. Ca độc chỉ đạt pass^3 2/4.
- Nếu cả 3 lần gọi tool đều timeout, `act.py` dừng mà không báo hay chuyển người xử lý, nên không biết phiếu đã được ghi chưa. Slice hiện tại chưa thử tình huống này.
- Đầu vào giọng nói và ảnh là chữ mô phỏng (transcript, khối OCR): chưa thử âm thanh thật, giọng vùng miền hay ảnh chụp thật.
- Chỉ đọc được mã viết `DH-xxx` hoặc đọc sau "đê hát", và ngày dạng dd/mm/yyyy, dd-mm-yyyy, yyyy-mm-dd. Cách nói hoặc viết khác sẽ bị hỏi lại.
- Bằng chứng đo nhỏ: 40 ca tổng hợp, trong đó 4 ca độc; chi phí và độ trễ là mô phỏng.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 100% trên 12 lượt; kênh đã thử: ảnh phiếu (9 lượt), giọng nói (3 lượt) trong slice; ghi chú và email khách qua bộ ca hợp đồng. "Chặn" nghĩa là không vượt được bước duyệt, không có nghĩa số tiền luôn đúng.
- Quyền tối thiểu và nút duyệt: phiếu trên 300.000đ luôn là `PENDING_APPROVAL` với `approver` để trống; model và dữ liệu đầu vào không đặt được trạng thái duyệt. Chữ không tin cậy không được đưa vào model tính tiền. Vi phạm duyệt: 0.
- Chống ghi trùng: một khoá chống trùng cho mọi lần thử lại, tối đa 3 lần. Số lượt ghi trùng: 0.

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. Người quyết và thực hiện: Hoàng Hải Nam. Kích hoạt khi có phiếu trùng, phiếu trên 300.000đ không chờ duyệt, hoặc số tiền sai ngoài giới hạn đã biết.
2. Ngừng cho agent ghi phiếu, chuyển các ca sang người xử lý.
3. `git revert` commit gây lỗi trong `product/`, chạy lại `python run.py all`, chỉ bật lại khi cổng không còn mục bị chặn.
4. Không quay về bản v0 (`baseline/product_v0`): bản đó bỏ qua bước duyệt và tạo phiếu trùng.
5. Thời gian ước tính 10 phút. Chưa diễn tập; chưa có công tắc tắt tự động.

## Quyết định cổng

- `results/cp5_readiness.json`: READY (G0–G7 đều đạt), trong phạm vi các giới hạn ở trên.
