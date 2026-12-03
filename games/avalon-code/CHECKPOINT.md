# CP012 — Avalon Code USA — Lâu đài Frannelle và tuyến hoàng gia (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP011 đã đồng bộ commit 109ea72ce3d730bc3c806c496db80a4a70eff619.

- 585 ID có bản dịch mới (482 chuỗi nguồn khác nhau), đọc 897 đoạn thuộc 18 resource fm03. 122 ID trùng message_id, segment_index, source và translation_vi với bản trước, đã đối chiếu các cảnh tuyển quân, tương tác và UI lặp. 310 giữ nguyên, 2 deferred. Không ghi đè 9.851 bản dịch cũ. Tổng 10.436/31.208 đoạn có bản dịch (33,44%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: cổng lâu đài Frannelle, tuyển quân, Zeno-9, Olly/Great Spear/Desert's Curse, cuộc xét xử, bí mật Sylphy–Georg, Xenonbart, Valdo, Xenoncross, Laevateinn, Dorothea–Guri Guri và các mô tả lâu đài. Xem docs/CP012_LANGUAGE_NOTES.md và reports/CP012_report.json.
- Kiểm định hash nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ký hiệu/ngoặc, fullwidth và marker Nhật. Hợp nhất bằng merge_cp012.py và cmp khớp byte. 12 vị trí mới cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 28 đoạn Nhật deferred (26 trước và 2 mới). CP013 ưu tiên fm03_27_00.msd (460 đoạn nguồn), sau đó các resource kế tiếp theo cảnh. Không dịch lại 10.436 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP011 overlay SHA-256 73ca0150d8b1d010021b37da02df050090277ac77c4479c3a45843e78b8d82b6.

```sh
python tools/merge_cp012.py SOURCE CP011_combined_overlay.jsonl translations/CP012_patch.jsonl.xz.b64 out/CP012_combined_overlay.jsonl
```

Patch explicit 585 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw d375d2c5ce673bbea3b45c91a2328844fffcabcbf79677424354a2a1f9ae817d. Overlay 10.436 hàng SHA-256 4240d582386a423fdd9ac7a99ed154cd24c5b03589ed54132ba2ad2b96bcbab6. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo và công cụ; các file công cụ nằm ở gốc ZIP, không ở thư mục tools. Không chứa ROM.
