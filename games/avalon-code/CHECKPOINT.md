# CP013 — Avalon Code USA — Dorothea và Fro (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP012 đã đồng bộ commit d35d517ecc40cc2b7ded769d928ac8453398814c, kiểm tra 5 blob khớp gói ZIP.

- 449 ID có bản dịch mới (407 chuỗi nguồn khác nhau), đọc 697 đoạn ở fm03_27_00.msd và fm04_00_00.msd. 95 ID có cùng message_id, segment_index, source và translation_vi với bản cũ sau khi đối chiếu ngữ cảnh. 248 giữ nguyên, không có deferred mới. Không ghi đè 10.436 bản dịch cũ. Tổng 10.885/31.208 đoạn có bản dịch (34,88%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: Dorothea và Valdo, đọc sách cổ cùng Sylphy, tỏ tình, nhiệm vụ Dorothean/Guri Guri, Fro và biệt danh, thoát ngục qua nghĩa trang, Cream Cake, giao Mystic Jewels. 2 câu Nhật có bản dịch; giữ nhãn, tên riêng và mã gốc. Xem docs/CP013_LANGUAGE_NOTES.md và reports/CP013_report.json.
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, fullwidth và marker Nhật; hợp nhất bằng merge_cp013.py và so byte thành công. 13 vị trí mới cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 28 đoạn Nhật deferred trước đó. CP014 tiếp fm04_01_00.msd (5 đoạn), fm04_02_00.msd (91 đoạn), fm04_03_00.msd (47 đoạn) và các resource fm04 tiếp theo theo cảnh. Không dịch lại 10.885 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP012 overlay SHA-256 4240d582386a423fdd9ac7a99ed154cd24c5b03589ed54132ba2ad2b96bcbab6.

```sh
python tools/merge_cp013.py SOURCE CP012_combined_overlay.jsonl translations/CP013_patch.jsonl.xz.b64 out/CP013_combined_overlay.jsonl
```

Patch explicit 449 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 05c0ca19134b126fdf67deacca37cd2dc72fd61a1b5f2b711ce599071b4725f5. Overlay 10.885 hàng SHA-256 ead7c63dcabd2458b21601f2eccd9f398e23aaee07a9eddbd8c3c29b2c79c909. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập và công cụ; các file công cụ ở gốc ZIP. Không chứa ROM.
