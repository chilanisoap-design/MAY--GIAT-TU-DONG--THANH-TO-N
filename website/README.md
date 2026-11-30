# Website tikila.vn — 6 trang SEO giai đoạn 1

Chỉ dùng cho **tikila.vn**. Không đưa lên tikila.com.vn.

## Có gì trong thư mục này
| Đường dẫn trên web | File | Từ khóa chính |
|---|---|---|
| /thiet-bi-thanh-toan-may-giat/ | `thiet-bi-thanh-toan-may-giat/index.html` | thiết bị thanh toán máy giặt, máy giặt quét mã QR |
| /bang-gia/ | `bang-gia/index.html` | giá máy giặt quét mã QR |
| /giai-phap-nha-tro/ | `giai-phap-nha-tro/index.html` | máy giặt thu tiền tự động nhà trọ, tiết kiệm giặt |
| /huong-dan-lap-dat/ | `huong-dan-lap-dat/index.html` | máy giặt tự động quét mã, dòng máy tương thích |
| /hoi-dap/ | `hoi-dap/index.html` | hỏi đáp (có FAQ schema cho Google) |
| /lien-he/ | `lien-he/index.html` | lắp đặt toàn quốc |

- `assets/trang.css`: giao diện chung của 6 trang (cùng màu trang chủ).
- `sitemap.xml`: sitemap mới, 8 trang (trang chủ, 6 trang mới, chính sách quyền riêng tư).
- `_tao-trang.py`: nội dung gốc. Muốn sửa chữ thì sửa file này rồi chạy `python3 website/_tao-trang.py` để tạo lại các trang.
- Ảnh dùng sẵn của trang chủ: `/media/site/logo.png`, `/media/site/thuc-te-1.jpg`, `thuc-te-2.jpg`, `thuc-te-3.jpg`.

## Đưa lên server
Chép các thư mục/file trên vào **thư mục gốc của website tikila.vn** (cùng chỗ đang có `index.html` trang chủ, `robots.txt`, `sitemap.xml`, `chinh-sach-quyen-rieng-tu/`):

```
assets/trang.css
thiet-bi-thanh-toan-may-giat/  bang-gia/  giai-phap-nha-tro/
huong-dan-lap-dat/  hoi-dap/  lien-he/
sitemap.xml   (ghi đè file cũ)
```
Không cần chép `README.md` và `_tao-trang.py`.

Sau khi chép, mở thử từng địa chỉ, ví dụ https://tikila.vn/bang-gia/ .

## Thêm liên kết từ trang chủ (quan trọng cho SEO)
Google tìm trang mới nhanh hơn khi trang chủ có link tới. Thêm vào chân trang (`<footer>`) của `index.html` trang chủ, ngay trên dòng "Chính sách quyền riêng tư":

```html
<div style="display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:6px">
  <a href="/thiet-bi-thanh-toan-may-giat/" style="color:#a9bde3">Sản phẩm</a>
  <a href="/bang-gia/" style="color:#a9bde3">Bảng giá</a>
  <a href="/giai-phap-nha-tro/" style="color:#a9bde3">Giải pháp nhà trọ</a>
  <a href="/huong-dan-lap-dat/" style="color:#a9bde3">Hướng dẫn lắp đặt</a>
  <a href="/hoi-dap/" style="color:#a9bde3">Hỏi đáp</a>
  <a href="/lien-he/" style="color:#a9bde3">Liên hệ</a>
</div>
```

## Sau khi đưa lên: Google Search Console
1. Sơ đồ trang web → gửi lại `https://tikila.vn/sitemap.xml`, kiểm tra trạng thái "Thành công" và số URL = 8.
2. Kiểm tra URL → dán từng trang mới → "Yêu cầu lập chỉ mục".
3. Vài ngày sau: mục "Cải tiến" → "Câu hỏi thường gặp" (FAQ) xem có lỗi không.

## Còn thiếu, cần anh Nghĩa bổ sung
- Địa chỉ văn phòng/kho và giờ làm việc (trang Liên hệ, cần cho Google Business Profile) — đang để `TODO(TIKILA)` trong `_tao-trang.py`.
- Danh sách model máy giặt cụ thể đã lắp được (trang Hướng dẫn lắp đặt).
