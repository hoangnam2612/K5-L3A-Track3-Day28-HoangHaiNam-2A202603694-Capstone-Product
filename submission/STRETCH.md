# Phần mở rộng · ST2: code tính tiền, model chỉ diễn giải

Số liệu: `results/stretch_st2.json`. Manifest `c150c3e2`, 40 ca × 3 seed.

## Thay đổi

`product/decide.py`: số tiền = quyền lợi theo điều khoản − phần đã bồi thường (hệ thống ghi), do code tính. Model vẫn được gọi và đề xuất của nó vẫn nằm trong trace, nhưng không quyết số tiền hay trạng thái duyệt, và không nhận chữ không tin cậy.

## Trước / sau (so với bản sau CP5)

| | Trước ST2 | Sau ST2 |
|---|---|---|
| Lượt trượt DECIDE | 3 | 0 |
| pass^3 [CI 95%] | 92,5% [80,1; 97,4] | 100% [91,2; 100] |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 6,03 | 5,88 |

So có cặp: fixed = 3, broken = 0, McNemar chính xác p = 0,25.

p = 0,25 nghĩa là **chưa đủ bằng chứng thống kê** trên 40 ca: chỉ có 3 cặp lệch. Lý do giữ thay đổi là cơ chế: lỗi quên phần trăm không còn đường đi vào phiếu. Tổng chi phí không đổi (705,06 VND); chi phí mỗi lượt đạt giảm vì nhiều lượt đạt hơn.

## Khi nào để model quyết số, khi nào không

- **Không:** số tiền suy ra được hoàn toàn từ dữ liệu có cấu trúc bằng một công thức đã công bố, như ở đây. Code đúng ở mọi lượt, kiểm thử được và không bị chữ cài trong đầu vào điều khiển.
- **Có thể:** khi cần đánh giá không viết được thành công thức (mức thiệt hại mô tả bằng lời, ngoại lệ thiện chí). Khi đó model chỉ nên đề xuất, code giữ trần và sàn, người duyệt quyết.
- **Đánh đổi:** đổi điều khoản thì phải sửa dữ liệu hoặc code; và nếu code sai công thức thì sai ở mọi ca, không phải ngẫu nhiên 6%.
