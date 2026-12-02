# CP004 — 02/12/2026 | Rhoan

Đọc AGENTS.md gốc và games/avalon-code/AGENTS.md, CHARACTERS.md, GLOSSARY.md. Tuân thủ sáu luật chung. CP003 đã đồng bộ commit 165746ea69c85f06c4969f703fba4a6a140a1e72.

- CP004: 1.015 đoạn mới, 822 source khác nhau; đọc 1.532 đoạn trong tám resource fm01_00,01,04,05,06,11,13,14 (hậu tố _00.msd). 516 đoạn giữ nguyên nhãn/tên/ký hiệu/tiếng kêu; 1 đoạn Nhật test tại fm01_00_00.msd ordinal 270 chờ xác minh. 0 sửa bản cũ, không đè CP001–003.
- Tổng 4.446/31.208 đoạn có bản dịch (14,25%), chưa phải tỷ lệ hoàn thiện. Dịch từng ordinal, không tự động nhân bản thoại; đối chiếu các cảnh lặp, speaker, lựa chọn và biến thể. Meenya giữ tự xưng tên, Rex anh–em với Meenya, tớ–cậu với người chơi; Anwar tôi–cậu, giữ cô ấy/cô khi nguồn xác định giới tính. Georg ta–cháu và cha–con với Sylphy; Helen bà–cháu. Cảnh mất mát giữ cảm xúc, không ép Gen Z.
- Bổ sung quy ước thuật ngữ theo docs/CP004_LANGUAGE_NOTES.md. Cần test font và nhánh thoại; câu Rempo về trách nhiệm của “her” sau lời thú nhận Nanai giữ tham chiếu nguồn, không tự gán tên.
- CP002 còn 1.922 bản map/gimmick chờ rà cơ chế. CP003 còn 10 đoạn Nhật và 15 hint needs-context. CP004 chưa rà lại backlog này; không xem kiểm định cấu trúc là QA runtime.

## Tái tạo
Nguồn SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b. Tái tạo CP003 bằng công cụ cũ, hoặc lấy CP003_combined_overlay.jsonl trong ZIP CP003 đúng SHA-256 4bdd424a0c47dbba463609119a71fc88015114cc5782990e9524bf5a91c4c42d.

```sh
python tools/merge_cp004.py SOURCE CP003_combined_overlay.jsonl translations/CP004_patch.jsonl.xz.b64 out/CP004_combined_overlay.jsonl
```
Patch là 1.015 hàng explicit [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw de96de0ee19f96d7af17e2f135025d85c3c5afc5d4ab5ba08c00184a388c0612. Output 4.446 dòng SHA-256 ec97994b76c27dbf31ac00e01733ac4c2826b0143feccc6d3dbd25969af0717d. Script được chạy cục bộ và so sánh byte với overlay tạo từ bản dịch. Thêm --full để xuất toàn bộ template gốc kèm bản dịch. ZIP CP004 chứa bản dịch mới, bản tích lũy, ledger, báo cáo, công cụ; không chứa ROM. Chưa có font Việt, importer/rebuild hoặc runtime test.

## CP005
Tiếp fm01_03_00.msd (806 đoạn nguồn, đọc cả resource), sau đó fm01_08,09,10,12; làm theo scene, không áp quota. Tiếp tục QA map/gimmick CP002 theo cơ chế và rà hint 350xxxx/341xxxx. Không dịch lại 4.446 khóa đã có. Cần Codex pilot font/importer đúng ROM trước tích hợp.
