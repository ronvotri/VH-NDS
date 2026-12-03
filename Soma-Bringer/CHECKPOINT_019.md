# CP019 — Importer thử nghiệm cho menu Soma Bringer (Japan)

Nhánh `soma-bringer-tech` bắt đầu từ CP018 tại commit `02ae0787f1e9380b9e8ab721d7484377cbc3166c`. Công cụ `tools/menu_import.py` dùng Python 3.10 trở lên và đọc ZIP nguồn theo SHA-256 trong manifest.

## Kết quả kiểm tra ngày 03/12/2026

- ZIP nguồn đúng SHA-256, 18/18 mục trong `SHA256SUMS.txt` khớp. Đối chiếu trực tiếp khóa từ hai JSONL nguồn cho thấy đủ 13.523 bản ghi canonical và 354 dòng review, không trùng khóa. 100 gợi ý có điều kiện và cả 24 chuỗi CP932 không round-trip đều nằm trong review.
- Dựng lại 5 file menu, tổng cộng 1.359 bản ghi, khớp SHA-256 nguyên file. Đã đối chiếu `raw_hex`, `padding_hex`, con trỏ và thứ tự bản ghi. 838 dòng credit giữ nguyên.
- Trong 521 bản ghi canonical của menu, 14 dòng giữ nguyên byte nguồn. 55 bản nháp mã hóa được bằng CP932 và có mã tương ứng trong bảng DFN nguồn. 452 bản nháp cần remap trước khi chèn.
- Thử chèn ba dòng canonical vào hai DAT riêng. `menutxt.dat` index 178 và 238 đọc lại thành `Kho` và `Tai nghe`. `soltxt.dat` index 16 giữ thẻ màu trong `<c2>Form`. Kích thước giữ nguyên ở 8.192 và 6.144 byte. Đã thử cả trường hợp con trỏ vượt u16, hết padding cuối, NUL trong nội dung và index ngoài bảng.

## Chạy thử cục bộ từ thư mục Soma-Bringer

```sh
python tools/menu_import.py /path/to/Soma_Bringer_Japan_Ban_Giao_Viet_Hoa.zip

python tools/menu_import.py /path/to/Soma_Bringer_Japan_Ban_Giao_Viet_Hoa.zip \
  --menu menutxt --index 178 --index 238 --out menu-smoke.dat
```

Có thể thêm `--rom /path/to/clean.nds` và đổi `--out` thành đường dẫn ROM thử mới. Chế độ này yêu cầu ROM YBSJ rev0 đúng SHA-256 trong manifest, xác minh byte gốc tại vùng menu, rồi thay đúng vùng đó bằng DAT có cùng kích thước. Offset, kích thước phần chứa và các byte ngoài vùng thay thế được giữ nguyên. Công cụ ghi vào đường dẫn mới.

Chưa có ROM gốc trong phiên này để chạy nhánh `--rom` trên file thật, đo chiều rộng, thử font hoặc kiểm tra boot trong giả lập. 354 dòng review, 89 mục chú thích tiếng Nhật và tên tiếng Anh tạm vẫn cần bằng chứng về cấu trúc hoặc ngữ cảnh trước khi chốt. Bước tiếp theo là đối chiếu DFN trên ROM gốc và xác nhận hiển thị vài dòng menu trước khi mở rộng sang hội thoại.
