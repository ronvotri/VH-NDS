# CP011 — Avalon Code USA — Sylphy, Georg và hoàng gia (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP010 đã đồng bộ commit 4a78f7b5add9974526a218b6984fa4eae9d488c3.

- 853 ID có bản dịch mới (644 chuỗi nguồn khác nhau), đọc 1.210 đoạn ở fm02_23,24,25,26,27. 394 ID có cùng message_id, segment_index, source và translation_vi với bản cũ; đã đối chiếu từng cảnh/biến thể cùng chức năng, không nhân bản tự động. 356 giữ nguyên, 1 deferred. Không ghi đè 8.998 bản dịch cũ. Tổng 9.851/31.208 đoạn có bản dịch (31,57%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: Sylphy–Georg và tái thiết Rhoan, thuốc Elf's Tears, Test of Wits, Dorothea–Xenonbart, Selfish (SELF) Code, Vis, Mieli, Fana, Helen và Kamui; đối chiếu 30 loài hoa với CP005. 5 đoạn Nhật có bản dịch; giữ dấu gốc. fm02_26 ordinal 7 là câu thử hội thoại Nhật, deferred. Xem docs/CP011_LANGUAGE_NOTES.md.
- Kiểm định hash nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ký hiệu/ngoặc, fullwidth và marker Nhật. Hợp nhất bằng merge_cp011.py và cmp khớp byte. 11 dòng dịch mới cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 26 đoạn Nhật deferred (25 trước và 1 mới). CP012 tiếp fm03_00_00.msd (127 đoạn), fm03_01_00.msd (43 đoạn), fm03_02_00.msd (12 đoạn), các resource fm03 tiếp theo theo cảnh. Không dịch lại 9.851 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP010 overlay SHA-256 9db1e56d95755bd48da422201802916487ebc1abfb90f0e08dccd0d1c9aac882.

```sh
python tools/merge_cp011.py SOURCE CP010_combined_overlay.jsonl translations/CP011_patch.jsonl.xz.b64 out/CP011_combined_overlay.jsonl
```

Patch explicit 853 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 567345acc9ba2c7a0e21644f0a3e80738de23bccbcd6e44a90e748b6febf85b8. Overlay 9.851 hàng SHA-256 73ca0150d8b1d010021b37da02df050090277ac77c4479c3a45843e78b8d82b6. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo và công cụ. Không chứa ROM.
