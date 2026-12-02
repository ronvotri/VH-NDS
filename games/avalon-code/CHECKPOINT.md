# CP008 — Avalon Code USA — Cảnh trong phòng và tình cảm (02/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP007 đã đồng bộ commit 886c28f43710b3c3e8219db6d19ecb05d2c4b1ef.

- CP008: 618 bản dịch mới, 402 chuỗi nguồn khác nhau, đọc 1.362 đoạn fm02_00_00.msd. Giữ nguyên 744 đoạn (480 nhãn, 190 khoảng trống, 73 dấu câu/placeholder tên, 1 tiếng cười), không ghi đè 6.798 bản dịch cũ. Tổng 7.416/31.208 đoạn có bản dịch (23,76%).
- Đã xử lý hướng dẫn sau Kullervo, đếm ngược giải đấu, Rex (bạn thân và người yêu), nhánh tỏ tình/đồng ý/từ chối NPC và Spirit, đoán giọng, nội thất/phòng nghỉ. Dịch theo ordinal, không tự động nhân bản. Xem docs/CP008_LANGUAGE_NOTES.md.
- 6 ordinal cần kiểm chứng runtime (39,55,91,144,1080,1081), không phải 6 đoạn dịch bổ sung. Giữ tên Creation Door, nhánh phản bội Rex, lời nói nhầm và tự sửa của Duran. Kiểm định hash nguồn, khóa ghép, không trùng, metadata, NFC, token/số/LF/CR/ký hiệu/ngoặc; hợp nhất và so byte thành công. Chưa test ROM/font/runtime.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 24 đoạn Nhật chờ xác minh. CP009 ưu tiên fm02_01_00.msd (472 đoạn nguồn) và các tài nguyên fm02 tiếp theo theo cảnh; không dịch lại 7.416 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP007 overlay SHA-256 bcfb0ac5ed77532594bbb0dc2dab62ff8944e288debff8a3d28fcc66ed32ad82.
```sh
python tools/merge_cp008.py SOURCE CP007_combined_overlay.jsonl translations/CP008_patch.jsonl.xz.b64 out/CP008_combined_overlay.jsonl
```
Patch explicit 618 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], hash raw 97af0d99276950617e6c2660b10c1660dd78fd0a4a82030e5db24187ae60a52e. Overlay 7.416 hàng SHA-256 16bb6c8044600fced1a54ddba8cdabe022e7974700b4c38dd2bd5bce581ce067. Thêm --full để tạo template đầy đủ. Không chứa ROM.
