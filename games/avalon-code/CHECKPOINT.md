# CP015 — Avalon Code USA — Pháo đài, đại họa và Valdo (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật, glossary và PROMPT_CLOUD.md. CP014 đã đồng bộ commit 7b569e8b8972f99a934dc5981dc6a950a96f1cda.

- 437 ID có bản dịch mới (276 chuỗi nguồn khác nhau), đọc 665 đoạn ở toàn bộ 10 resource fm06 có text. 60 ID có cùng message_id, segment_index, source và translation_vi với bản cũ sau khi đối chiếu; 72 cặp ordinal của cảnh đại họa được đối chiếu giữa fm06_00 và fm06_04, lưu reviewed_pairs.json trong ZIP. 224 giữ nguyên, 4 deferred. Không ghi đè 11.287 bản dịch cũ. Tổng 11.724/31.208 đoạn có bản dịch (37,57%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: lính đế quốc hóa quái, đại họa cuối cùng và Spirit, Haochy tìm Neaki, pháo đài, Heath, Valdo và Dorothea/Xenonbart thương lượng hòa bình, Restored/ATNM, Holy/SELF, Waiselgand, Ultimate Blast. 1 câu Nhật dịch trực tiếp, 4 câu Nhật chứa ヒョウ chờ xác minh. Xem docs/CP015_LANGUAGE_NOTES.md và reports/CP015_report.json (các file tương ứng nằm ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, khoảng trắng cuối từng dòng, dấu Nhật; hợp nhất bằng merge_cp015.py và so byte thành công. 27 dòng mới cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 32 đoạn Nhật deferred (28 cũ + 4 mới). CP016 tiếp nhóm fm07 (6 resource, 130 đoạn nguồn) rồi fm08 theo cảnh. Không dịch lại 11.724 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP014 overlay SHA-256 4448bf72f8c76b94ee309dbcf65c8791d4ebed459e50a3232feb578d5dbe05d8.

```sh
python tools/merge_cp015.py SOURCE CP014_combined_overlay.jsonl translations/CP015_patch.jsonl.xz.b64 out/CP015_combined_overlay.jsonl
```

Patch explicit 437 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 7b4f6dda4e98b0b028f1c0c93d7391a354f98ed84f015c177d80d165506743cc. Overlay 11.724 hàng SHA-256 310e3114e269e84f8fde4493dba1ea26f0c573071bff8e8856ad54706ea8e43c. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập, cặp ordinal đối chiếu và công cụ. Công cụ ở gốc ZIP. Không chứa ROM.
