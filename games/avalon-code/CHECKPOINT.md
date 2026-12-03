# CP020 — Avalon Code USA — Các event cuối và Book of Prophecy (03/12/2026)

CP019 đã đồng bộ commit 5d0ba6d8a97a44a6f2fda33b594fc7f94f1bf384. Đọc quy chuẩn repo/game, ma trận nhân vật, glossary, PROMPT_CLOUD.md; kiểm tra SHA-256 nguồn và overlay trước.

- 429 ID có bản dịch mới (417 chuỗi nguồn khác nhau), đọc 710 đoạn ở 23 resource (17 event còn lại + 6 Book). 277 giữ nguyên, 4 deferred mới. Không ghi đè 13.841 khóa cũ. Tổng 14.270/31.208 đoạn có bản dịch (45,73%); không phải tỷ lệ bản chơi được.
- Hoàn tất rà văn bản các resource ev còn lại; dịch 245 đoạn event, 60 mô tả hoa, 26 đoạn xem lại cốt truyện, 53 giải thích icon, 10 đoạn quiz/thống kê, 27 câu hỏi New World, 8 hồ sơ Spirit. Xem docs/CP020_LANGUAGE_NOTES.md và reports/CP020_report.json trên GitHub (tương ứng ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, metadata, NFC, token/số/LF/CR/ngoặc, khoảng trắng cuối từng dòng, dấu Nhật; mở rộng kiểm tra nhãn ngoặc vuông, dấu % và ●Hero● cho CP020. Tái tạo bằng merge_cp020.py và so byte thành công. 45 ghi chú cần xác minh runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật deferred (35 cũ + 4 test), 1.922 map/gimmick cần rà cơ chế, 15 hint cần ngữ cảnh. CP021 ưu tiên Book hồ sơ NPC, lịch sử/thông báo, mô tả Item, vũ khí và quái; sau đó các UI, Spirit hint và minigame. Không dịch lại 14.270 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP019 overlay SHA-256 63c7e5e99a71faad1004b3d8418d3b6136d52d4677756ee5dcc0e1106280f2b4.

```sh
python tools/merge_cp020.py SOURCE CP019_combined_overlay.jsonl translations/CP020_patch.jsonl.xz.b64 out/CP020_combined_overlay.jsonl
```

Patch explicit 429 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 1561b2ae61049948b65f44d91f999cc014a38ca1b49e7e3bd88ca1603fe1b30c. Overlay 14.270 hàng SHA-256 b8051e35020a97bd8d6a0f092d7fa8560f0e69a0e02846a905a87d3f9063d015. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, bảng biên tập và công cụ; công cụ nằm ở gốc ZIP. Không chứa ROM.
