# CP016 — Avalon Code USA — Giải phong ấn Spirit, Rudrud và Gim (03/12/2026)

CP015 đã đồng bộ commit 51d51302865108511eca6ea72c26700514454f92. Đọc quy chuẩn repo và game, ma trận nhân vật, glossary, PROMPT_CLOUD.md; kiểm tra hash nguồn và overlay trước.

- 520 ID có bản dịch mới (451 chuỗi nguồn khác nhau), đọc 769 đoạn trong 33 resource có text thuộc fm07–fm11. 248 giữ nguyên, 1 deferred. 72 ID khớp source/ID/bản dịch trước, 22 cặp cùng ID được kiểm định đối chiếu trong batch; dịch từng ordinal, không tự động nhân bản. Không ghi đè 11.724 khóa cũ. Tổng 12.244/31.208 đoạn có bản dịch (39,23%); chưa phải tiến độ bản chơi được.
- Cảnh giải phong ấn Neaki, Amorphes, Fire Dragon Untamo, tượng băng và mảnh ICE; kho báu, rừng và quân đế quốc; Rudrud dạy Flying Hammer, nhiệm vụ búa, bông hoa, Power Headdress, Gim, Nanai/Sylphy/Fana. Xem docs/CP016_LANGUAGE_NOTES.md và reports/CP016_report.json trên GitHub (tệp tương ứng nằm ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, khoảng trắng cuối từng dòng, dấu Nhật và 22 cặp đối chiếu. Hợp nhất bằng merge_cp016.py và so byte thành công. 41 vị trí cần xác minh runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 33 đoạn Nhật deferred (32 cũ + 1 mới). CP017 tiếp nhóm fm12 (167 đoạn nguồn) và fm13 theo từng cảnh, ưu tiên các resource có nhiều hội thoại. Không dịch lại 12.244 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP015 overlay SHA-256 310e3114e269e84f8fde4493dba1ea26f0c573071bff8e8856ad54706ea8e43c.

```sh
python tools/merge_cp016.py SOURCE CP015_combined_overlay.jsonl translations/CP016_patch.jsonl.xz.b64 out/CP016_combined_overlay.jsonl
```

Patch explicit 520 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 3bdfc7c55f038f48062b60b472a9d7c0f7ebf28ab309cbe269373e42c874d35f. Overlay 12.244 hàng SHA-256 ace6347d139e7d2502a99174a9b69f08c786939118aeedba4926dfc1e48a81da. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập, cặp ordinal đối chiếu và công cụ. Công cụ nằm ở gốc ZIP. Không chứa ROM.
