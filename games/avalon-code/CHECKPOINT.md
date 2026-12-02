# CP002 — 02/12/2026

Tiếp tục CP001 (09f1725551bd033f6e88800aa5911795f5a0dd2f). 2.565 đoạn dịch mới, 230 chuỗi nguồn khác nhau, 232 quy tắc theo resource/ID/nguồn. Tổng 2.770/31.208 = 8,88%, chưa tính các nhãn giữ tiếng Anh, đoạn trống hoặc debug là dịch. 1.850 map, 72 gimmick, 615 Spirit hint, 28 fm00_01_00.msd (ordinal 100–135, trừ tên/trích dẫn speaker). Không chồng CP001. 11 mục deferred CP001 vẫn cần rà.

## Khôi phục dữ liệu CP002
Giữ đúng segments_template.jsonl gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b. File translations/cp002_rules.b64 là UTF-8 rule table gzip + base64, không phải ROM; rules hash sau giải nén e467d114f2fe2095d5ffd2791567b3916f00a971ef96b524cf56de77620af9be. Chạy từ games/avalon-code:
```sh
python tools/expand_cp002.py /path/to/segments_template.jsonl translations/cp002_rules.b64 translations/CP001_compact.jsonl out/cp002
```
Tạo CP002_compact.jsonl (SHA-256 2eedd6571b67afa6293085bd0831c6144358c8872081cab728453ac8e8994d4e), CP002_translations.jsonl và CP002_report.json. Gộp compact CP001 và CP002, kiểm tra key riêng, rồi áp dụng bằng tools/apply_overlay.py với template gốc. Không ghi đè source.

## Quy tắc và giới hạn
- Chỉ tái sử dụng mục tiêu nhiệm vụ giống nhau trong map/gimmick cùng nội dung và các hint trùng nguồn trong đúng family. Không dịch hàng loạt hội thoại theo chuỗi lặp. Giữ tên skill, Code, School, vũ khí, tên nhân vật/địa danh tiếng Anh. Duran tớ/cậu; Spirit theo ma trận CP000.
- Đã kiểm định source hash, không trùng key, không đè CP001, NFC, thứ tự token, số, dấu ngoặc ngoài, khoảng trắng cuối; chưa test font, độ rộng chữ, ROM hoặc runtime. Rà lại ngữ cảnh 'silver enemies' và các mục tiêu đặc thù khi chạy game.
- CP003 ưu tiên các mẫu hint còn thiếu, resource Spirit đối thoại hướng dẫn, UI, bản đồ lore, rồi scene. Đọc nguồn gốc để xác định context; không tính giữ nguyên là đã dịch. Tăng batch theo cụm chức năng có thể xác minh, không ép số lượng với hội thoại dài.
