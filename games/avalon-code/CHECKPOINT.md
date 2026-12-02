# CP009 — Avalon Code USA — Gustav, Duran và Rex (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP008 đã đồng bộ commit 417a71659e5c11d022e122b4d066d81d58428f6e.

- 746 đoạn mới (596 chuỗi nguồn khác nhau), đọc 1.095 đoạn ở fm02_01,02,05,06,07,08,09,10. 348 giữ nguyên, 1 đoạn Nhật dạng ghi chú kỹ thuật chờ ngữ cảnh. Tổng 8.162/31.208 đoạn có bản dịch (26,15%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo từng cảnh: Gustav dạy kiếm/Whirlwind Blade, lời Heath về Kullervo, Duran đối chất với cha, Rex nhớ Meenya, tutorial Code và Spirit. 17 đoạn Nhật có ngữ cảnh đủ rõ được dịch; tất cả có cờ xác minh nhánh. Đối chiếu scene lặp với CP001–008, không tự động mở rộng thoại; không sửa 7.416 khóa cũ. Xem docs/CP009_LANGUAGE_NOTES.md.
- Đã kiểm định nguồn/prior SHA-256, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ký hiệu/ngoặc, khoảng trắng, dấu chấm than fullwidth và ngoặc Nhật. Hợp nhất bằng merge_cp009.py và cmp khớp byte. 21 vị trí cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 25 đoạn Nhật còn deferred (24 trước và 1 mới). CP010 ưu tiên fm02_11_00.msd (375 đoạn), fm02_12_00.msd (134 đoạn), rồi các resource fm02 tiếp theo theo cảnh. Không dịch lại 8.162 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP008 overlay SHA-256 16bb6c8044600fced1a54ddba8cdabe022e7974700b4c38dd2bd5bce581ce067.

```sh
python tools/merge_cp009.py SOURCE CP008_combined_overlay.jsonl translations/CP009_patch.jsonl.xz.b64 out/CP009_combined_overlay.jsonl
```

Patch explicit 746 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 9ddaeb0be1a8353063420078c01050de7c4095c32013855cf8284c8df8dcf677. Overlay 8.162 hàng SHA-256 22ccc48fc93d99096a917501359015d86e81ba58a732d1f82c7cfee7d886c659. Thêm --full để xuất template đầy đủ. ZIP CP009 có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo và công cụ. Không chứa ROM.
