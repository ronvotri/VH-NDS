# CP014 — Avalon Code USA — Hidden Meia, Kullervo và Ur (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP013 đã đồng bộ commit a88d1d7dcf362ff47f485de2f4a63a2d3f3ac4e3.

- 402 ID có bản dịch mới (328 chuỗi nguồn khác nhau), đọc 608 đoạn ở 39 tài nguyên: 33 fm04 còn lại và 6 fm05 có text. 60 ID có cùng message_id, segment_index, source và translation_vi với bản cũ sau khi đối chiếu ngữ cảnh; 206 giữ nguyên, 0 deferred mới. Không ghi đè 10.885 bản dịch cũ. Tổng 11.287/31.208 đoạn có bản dịch (36,17%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: Kullervo/Valdo và Werman, Heath, Hidden Meia, cuộc thẩm vấn, các nhân chứng và người thân NPC, kho báu, các trận Judgment Link, ghi chú General Sword, giải cứu Ur và mô tả môi trường fm05. 13 đoạn Nhật có bản dịch; một marker Nhật kèm dấu câu giữ nguyên. Xem docs/CP014_LANGUAGE_NOTES.md và reports/CP014_report.json trên GitHub (các file tương ứng nằm ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, fullwidth và marker Nhật; hợp nhất bằng merge_cp014.py và so byte thành công. 32 dòng mới và 1 marker cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 28 đoạn Nhật deferred trước đó. CP015 tiếp fm06 (10 resource không rỗng, 665 đoạn nguồn), ưu tiên tuyến Neaki và Haochy, xử lý theo từng cảnh. Không dịch lại 11.287 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP013 overlay SHA-256 ead7c63dcabd2458b21601f2eccd9f398e23aaee07a9eddbd8c3c29b2c79c909.

```sh
python tools/merge_cp014.py SOURCE CP013_combined_overlay.jsonl translations/CP014_patch.jsonl.xz.b64 out/CP014_combined_overlay.jsonl
```

Patch explicit 402 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw a0aed28607b8d00ea8caaea6e1dd359bac0e02e1fa138006ee15e15ad24eb841. Overlay 11.287 hàng SHA-256 4448bf72f8c76b94ee309dbcf65c8791d4ebed459e50a3232feb578d5dbe05d8. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập và công cụ; các file công cụ ở gốc ZIP. Không chứa ROM.
