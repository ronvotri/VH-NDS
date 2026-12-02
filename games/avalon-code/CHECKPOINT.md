# CP003 — 02/12/2026 | Dịch theo cảnh và QA ngữ cảnh

Đọc AGENTS.md ở gốc VH-NDS (main đã cập nhật 0f39a1855bce37d5fa9ed27648c4cd212d4f224d; avalon-code đồng bộ 7f7475b6337fcd6aecfb46cf8e62d3c6c36c8f40) và games/avalon-code/AGENTS.md v1.1. Không chạy theo số lượng, không nhân bản hội thoại. Đọc ma trận nhân vật/glossary trước khi dịch.

## Tiến độ
- CP001: 205; CP002: 2565; CP003: 661 mới (541 scenario/mô tả/hướng dẫn, 120 hint phòng) và 34 sửa bản cũ. Tổng 3431/31208 đoạn có bản dịch (10,99%). 532 source mới khác nhau. Không coi đây là tỷ lệ phát hành hoặc hoàn thiện runtime.
- Rà lại 793 đoạn cũ: 615 room hint và 178 scenario (759 giữ, 34 sửa). Đọc toàn bộ fm00_00_00.msd đến fm00_15_00.msd, ev02_00.msd và ev03_00.msd. Các đoạn mới của scenario được viết theo ordinal cụ thể; giữ đúng giọng từng nhân vật, nhánh tỏ tình theo giới tính được nguyên văn xác định, giữ tên Skill/Item/Code/địa danh EN.
- Room hint: đối chiếu 147 message_id 340xxxx ở cả Fire/Forest/Thunder/Ice/Ice2 (735 biến thể). Ba tài nguyên Fire/Forest/Thunder có đúng cùng nguyên văn ở từng ID; chỉ dùng chung dịch khi đối chiếu đúng chức năng gợi ý hệ thống, không áp vào 350xxxx (story). Giữ riêng số ít/số nhiều, ngoặc, câu bổ sung Code Scan và mâu thuẫn Fire/Forest Code. Chưa xác minh script/phòng trong game.
- Mâu thuẫn nguồn 3401604: Fire/Forest/Thunder = Forest Code, Ice/Ice2 = Fire Code. Giữ từng bản gốc. 3401649 (Stop the lightning) và 3401694 (lava piles) cần test cơ chế. 15 biến thể có cờ needs_context; không coi đã duyệt runtime.
- 306 đoạn giữ nguyên nhãn, ký hiệu, tên riêng. 10 đoạn Nhật ở fm00_01_00.msd ordinal 31,34,35,37,39,41,44,45,46,49 chưa xác minh script; dấu chấm Nhật ordinal 50 giữ nguyên. Không tính là dịch.
- 1922 đoạn map/gimmick CP002 còn phải rà theo cơ chế. Các hint cốt truyện 350xxxx và hướng dẫn 341xxxx của Spirit chưa làm ở CP003. Không có ROM/emulator/font test/importer/rebuild/patch chơi được.

## Tái tạo dữ liệu
Giữ đúng template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b. CP001 compact giữ nguyên; mở rộng CP002 bằng tools/expand_cp002.py và translations/cp002_rules.b64 theo checkpoint cũ.
```sh
python tools/expand_cp002.py SOURCE translations/cp002_rules.b64 translations/CP001_compact.jsonl out/cp002
python tools/merge_cp003.py SOURCE translations/CP001_compact.jsonl out/cp002/CP002_compact.jsonl translations/CP003_patch.jsonl.xz.b64 out/CP003_combined_overlay.jsonl --only-changed
```
CP003 patch là 695 hàng ID cụ thể [basename,ordinal,record_index,message_id,segment_index,translation_vi,new/revised,review], nén xz + base64 để truyền; không chứa quy tắc nhân bản thoại. Hash raw JSONL c970c17223cb5b660a8662974b52c9ec2d010498d84618f084d8f2465ab25b20; hash overlay 3431 dòng 4bdd424a0c47dbba463609119a71fc88015114cc5782990e9524bf5a91c4c42d. Script chạy cục bộ thành công; dùng bản zip CP003 để xem source/translation, ledger theo từng ID và mục cần ngữ cảnh. Kiểm tra token/số/LF/NFC/khoá ghép và sửa có chủ đích; không nhầm 34 sửa thành dịch mới.
- CP004: tiếp fm01_00_00.msd theo cảnh, đồng thời rà map/gimmick CP002 và hint riêng từng Spirit. Không bỏ qua QA ngữ cảnh; ưu tiên tiến độ chất lượng. Nếu có ROM thì pilot font/importer theo PROMPT_CLOUD.md trước tích hợp đại trà.
