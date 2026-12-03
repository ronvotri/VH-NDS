# CP025 — Avalon Code USA — Gợi ý Spirit (03/12/2026)

CP024 đã đồng bộ commit 09842f56156c02d04eda24b5d8290e74cf1292f3. Xác minh SHA-256 nguồn và overlay trước khi dịch.

- Rà 568 mục gợi ý trong 5 resource. 319 ID dịch mới (277 chuỗi nguồn khác nhau), 248 giữ nguyên, 1 deferred mới; không ghi đè 15.996 khóa cũ. Tổng 16.315/31.208 đoạn có bản dịch (52,28%).
- Index giữ nguyên tích lũy 13.895 mục, còn 998 mục chưa phân loại/chờ xử lý. Tỷ lệ tạm điều chỉnh 16.315/17.313 (94,24%); không phải tỷ lệ hoàn thành bản chơi được. 48 cặp Neaki đối chiếu cùng ID và thân câu; giữ các khác biệt về dấu câu và nhánh. Mieli 3500173 hoãn do double his spin-attack mơ hồ.
- Kiểm định khóa ghép, metadata, NFC, token, Code, LF/CR, số và khoảng trắng; merge_cp025.py tái tạo khớp từng byte. 21 ghi chú runtime. Xem docs/CP025_LANGUAGE_NOTES.md và reports/CP025_report.json. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật, 1.922 map/gimmick, 15 hint và 28 nhãn trang bị cũ; một gợi ý Mieli mới. CP026 ưu tiên 513 mục minigame, tiếp 414 New World và 71 mục pending khác. Không dịch lại 16.315 khóa cũ.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP024 overlay SHA-256 b8aa39becd272e28320c2d3dcfe455c820241ca8a194aa6342df047af06139d8.

```sh
python merge_cp025.py SOURCE CP024_combined_overlay.jsonl CP025_patch.jsonl.xz.b64 out/CP025_combined_overlay.jsonl
```

Patch explicit 319 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 7a4b614e2d66f8eedb4fdafda24af792e10be8f764f9330c6b1d2e16aa697b15. Overlay 16.315 hàng SHA-256 23696f9fca86efd27b6ba438fae824d5a4a5a16ce6209573b708882610b9388f. Thêm --full để xuất template đầy đủ. ZIP gồm overlay, patch, ledger, index, ghi chú, report, TSV và công cụ. build_cp025.py nhận ba đối số nguồn, overlay CP024, retained index CP024. Không chứa ROM.
