# CP006 — 02/12/2026 | Rhoan, Dorothea, Heath và tư vấn tình cảm

Đọc AGENTS.md cấp repo, games/avalon-code/AGENTS.md, CHARACTERS.md, GLOSSARY.md và ghi chú từng checkpoint. CP005: ad81900d4296a3ad92b3d20d9e6efab999c5d653. Tuân thủ sáu luật chung, không tự động nhân bản hội thoại, không ép quota.

- 902 đoạn mới, 659 nguồn khác nhau; 1.172 đoạn nguồn thuộc fm01_09_00.msd (656 nguồn, 445 dịch) và fm01_12_00.msd (516 nguồn, 457 dịch). 267 giữ nguyên tên, nhãn, ký hiệu, 3 tiếng Nhật chờ xác minh. Không sửa 5.353 bản dịch cũ. Tổng 6.255/31.208 đoạn có bản dịch (20,04%), không phải tỷ lệ hoàn thiện game.
- Dịch theo từng ordinal, đọc trọn hai resource. Cảnh Dorothea và Guri Guri, Heath và Valdo, Sylphy/Rex, phòng thủ Rhoan, tư vấn tình yêu của Vis. Không tự động nhân bản hội thoại. Các biến thể tư vấn có chung chức năng được đọc/đối chiếu theo từng ID; xem docs/CP006_LANGUAGE_NOTES.md.
- Kiểm định hash nguồn, khóa ghép, không chồng lấn, metadata, NFC, token/số/xuống dòng/ngoặc/ký hiệu, dấu chấm than fullwidth cho mục mới; tái tạo overlay rồi so byte với bản đã xuất. Không có ROM/emulator/font/importer/rebuild.
- Còn 1.922 đoạn map/gimmick CP002 chưa rà cơ chế, 15 hint CP003 chờ ngữ cảnh, 24 đoạn Nhật cộng dồn chờ xác minh. Giữ nguyên Nana ở fm01_12 ordinal 135, chờ xác minh tên nguồn.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP005 overlay SHA-256 b9d46b0d904da47a95d29395d752ea9f1eaa40730fc63466a2fd85ba7f5a7cec.
```sh
python tools/merge_cp006.py SOURCE CP005_combined_overlay.jsonl translations/CP006_patch.jsonl.xz.b64 out/CP006_combined_overlay.jsonl
```
Patch explicit 902 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi]; SHA-256 raw 5ecfcd25557a13f929d2587180fd886e6aa84ccecb97e1a0415b72d27ba1520f. Output 6.255 hàng SHA-256 56ded55cf18ae324d99b8333b7c22fb7aaaad0821dac381857e3f3372801149f. Thêm --full để tạo toàn bộ template. ZIP gồm patch, overlay tích lũy, ledger, mục giữ nguyên/chờ xác minh, báo cáo và công cụ. Không chứa ROM.

## CP007
fm01_10_00.msd (923 đoạn nguồn) chưa dịch; ưu tiên trọn cảnh giải đấu và các biến thể NPC. Không dịch lại 6.255 khóa đã có. Tiếp tục QA map/gimmick và Spirit hint khi có căn cứ, không tuyên bố PASS runtime.
