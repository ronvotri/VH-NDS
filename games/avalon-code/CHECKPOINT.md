# CP007 — Avalon Code USA — Giải đấu Rhoan (02/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP006 đã đồng bộ commit 3c4ae3c1f33f187cbbf712230b6ab0916c8ea7a1.

- 543 đoạn dịch mới, 352 nguồn khác nhau; đọc toàn bộ 923 đoạn fm01_10_00.msd. Giữ nguyên 380 đoạn (307 nhãn, 64 khoảng trống, 9 tên/ký hiệu/tiếng kêu), không ghi đè 6.255 bản dịch cũ. Tổng 6.798/31.208 đoạn có bản dịch (21,78%). Chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo từng ordinal: giải võ thuật, chọn trường phái, 6 giải Judgment Link, điều kiện đăng ký, phần thưởng, kết quả thắng/thua/hòa, tái đấu, thách đấu võ sư và các câu đáp quà tặng. Xem docs/CP007_LANGUAGE_NOTES.md. Cờ ngữ cảnh 42 và 193 không tính là bản dịch mới ngoài 543 đoạn đã nêu.
- Kiểm định nguồn, khóa ghép, không trùng ID, metadata, NFC, token/số/xuống dòng/ký hiệu/ngoặc, dấu chấm than fullwidth cho bản mới; tái tạo overlay và so byte thành công. Không có ROM, font Việt đã test, importer/rebuild hoặc kiểm thử game.
- Backlog còn 1.922 map/gimmick CP002 chưa rà cơ chế, 15 hint CP003 cần ngữ cảnh, 24 đoạn Nhật chờ xác minh. CP008 ưu tiên fm02_00_00.msd (1.362 đoạn nguồn), theo từng cảnh, không chạy quota hoặc tự động nhân bản thoại. Không dịch lại 6.798 khóa đã có.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP006 overlay SHA-256 56ded55cf18ae324d99b8333b7c22fb7aaaad0821dac381857e3f3372801149f.

```sh
python tools/merge_cp007.py SOURCE CP006_combined_overlay.jsonl translations/CP007_patch.jsonl.xz.b64 out/CP007_combined_overlay.jsonl
```

Patch explicit 543 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], hash raw 0cc8fecd83fbfbbeb699103f8ddc0014517a35fd02c0278b5472b8ed3102ae15. Overlay 6.798 hàng SHA-256 bcfb0ac5ed77532594bbb0dc2dab62ff8944e288debff8a3d28fcc66ed32ad82. Thêm --full để tạo template đầy đủ. ZIP gồm bản dịch mới, overlay tích lũy, patch, ledger, mục giữ nguyên, báo cáo và công cụ. Không chứa ROM.
