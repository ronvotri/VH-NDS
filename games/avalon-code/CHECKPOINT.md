# CP017 — Avalon Code USA — Mieli, Lauca và Heath (03/12/2026)

CP016 đã đồng bộ commit 3125892f62454d2ae06cff00fee13700e6fc11a2. Đọc quy chuẩn repo/game, ma trận nhân vật, glossary, PROMPT_CLOUD.md; xác minh SHA-256 nguồn và overlay trước.

- 684 ID có bản dịch mới (600 chuỗi nguồn khác nhau), đọc 989 đoạn trong 24 resource có text thuộc fm12–fm13. 305 giữ nguyên, 0 deferred mới. 94 ID khớp source/ID/bản dịch trước, kiểm định 41 cặp trong batch và 35 biến thể với bản cũ; dịch từng ordinal, không tự động nhân bản. Không ghi đè 12.244 khóa cũ. Tổng 12.928/31.208 đoạn có bản dịch (41,43%); chưa phải tiến độ bản chơi được.
- Cảnh Mieli trở lại cây khổng lồ, bông hoa cứu Fana, Lauca và Rudrud, dưỡng thương sau biến cố Rhoan, thư Fana và bạn bè, nhiệm vụ Stone Tusk, Heath truyền quyền thuật/Plana, Tuoni, đại họa châu chấu và Forest Hammer. Xem docs/CP017_LANGUAGE_NOTES.md và reports/CP017_report.json trên GitHub (tệp tương ứng ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, khoảng trắng cuối từng dòng, dấu Nhật và cặp đối chiếu. Hợp nhất bằng merge_cp017.py và so byte thành công. 50 vị trí cần xác minh runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 33 đoạn Nhật deferred cũ. CP018 tiếp nhóm fm14 và fm15 theo từng cảnh, ưu tiên resource có nhiều hội thoại. Không dịch lại 12.928 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP016 overlay SHA-256 ace6347d139e7d2502a99174a9b69f08c786939118aeedba4926dfc1e48a81da.

```sh
python tools/merge_cp017.py SOURCE CP016_combined_overlay.jsonl translations/CP017_patch.jsonl.xz.b64 out/CP017_combined_overlay.jsonl
```

Patch explicit 684 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 86eaa3a9cea6ac218b51780187923cf7c7419e5c836cb124ba208b9e16d11102. Overlay 12.928 hàng SHA-256 cd9f2eecf3593eb8b5549bc4710cadf5fc437d03d7fd2f1f4f6b0d07cf51611d. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập, các cặp ordinal đối chiếu và công cụ. Công cụ ở gốc ZIP. Không chứa ROM.
