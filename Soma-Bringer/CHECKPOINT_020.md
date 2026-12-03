# CP020 — Kiểm tra remap font và dung lượng menu

Tiếp từ CP019 trên nhánh `soma-bringer-tech`. Dùng đúng ZIP nguồn và 10 file canonical của CP018. Chạy từ thư mục `Soma-Bringer` với Python 3.10 trở lên.

```sh
python tools/font_preflight.py /path/to/Soma_Bringer_Japan_Ban_Giao_Viet_Hoa.zip
```

Công cụ xuất JSON gồm ký tự, số lần xuất hiện, mã CP932 thử nghiệm và dung lượng từng file menu. Phép thử đọc 14.715 bản ghi nguồn, kể cả credit và review, để tránh đụng mã đã thấy trong dữ liệu trích. Bảng DFN nguồn có 1.516 mã. Trong 13.342 bản nháp, có **105 ký tự** thiếu mã hoặc glyph dùng được với font gốc. Trong đó có 100 chữ Việt và 5 ký tự còn lại (`ä`, `ö`, `–`, `２`, `３`). Giữ nguyên nội dung, tên riêng và dấu câu.

Bộ remap thử dùng 105 mã trong vùng CP932 private-use, từ `F040` đến `F0A9` theo thứ tự mã hợp lệ. Các mã này vắng mặt trong bảng DFN và các bản ghi nguồn đã đối chiếu. Cả **13.342 bản nháp** mã hóa rồi giải mã lại đúng văn bản NFC. Công cụ giữ byte gốc cho bản ghi `keep_original` khi thử dựng lại menu.

## Dung lượng sau khi chèn toàn bộ bản nháp menu

Phép tính giữ kích thước DAT và padding giữa các bản ghi như CP019. Cột cuối đã chừa một byte NUL kết thúc chuỗi cuối.

| File | Bản nháp | Byte tăng do dịch | Padding cuối còn lại hoặc dung lượng thiếu |
| --- | ---: | ---: | ---: |
| `menutxt.dat` | 359 | 1.986 | Thiếu 1.917 byte |
| `soltxt.dat` | 120 | 1.100 | Thiếu 719 byte |
| `systxt.dat` | 10 | 33 | Còn 6 byte |
| `tutotxt.dat` | 18 | 324 | Thiếu 324 byte |

`systxt.dat` dựng và đọc lại thành công trong bộ nhớ với 10 dòng thử. Ba file còn lại cần khảo sát cách tăng hoặc dời tài nguyên trong ROM con. Cả 838 mục credit được giữ nguyên và kiểm tra lại khi dựng.

## Việc cần xác minh trên ROM YBSJ rev 0

Phép kiểm tra dùng báo cáo DFN từ ZIP, các chuỗi nguồn đã trích và bảng mã CP932 của Python. Chưa có bitmap glyph mới, chưa kiểm tra game đọc dải mã thử, chưa kiểm tra độ rộng chữ và chưa có bản ROM chạy thử. Font trong game có thể còn được dùng bởi các tài nguyên chưa trích. Cần kiểm tra cách loader đọc DFN, sau đó thử vài glyph có dấu trong `systxt.dat` trên ROM sạch trước khi chọn mã để sử dụng trong bản vá.
