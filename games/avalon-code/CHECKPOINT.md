# CP019 — Avalon Code USA — Olly, Ur và các vùng cuối (03/12/2026)

CP018 đã đồng bộ commit 646cf88a3a1e17c7a19070db1f78b7408ff268ed. Xác minh SHA-256 nguồn và overlay trước khi dịch.

- 255 ID có bản dịch mới (221 chuỗi nguồn khác nhau), đọc 319 đoạn ở 36 resource fm19–fm24. 64 giữ nguyên, 0 deferred mới. 25 cặp hội thoại Olly đối chiếu đầy đủ; 84 ID khớp ID/source/bản dịch cũ. Không ghi đè 13.586 khóa cũ. Tổng 13.841/31.208 đoạn có bản dịch (44,35%).
- Cảnh Olly đối đầu và thất bại, lời tiên tri Ellie, giải cứu Ur, lấy lại Book of Prophecy và Map Warp; các câu đố, kho báu, sa mạc và bờ biển. Dùng nhãn Rempo cho hai biến thể câu hỏi cản đường, khác bản trước; đánh dấu runtime. Xem docs/CP019_LANGUAGE_NOTES.md và reports/CP019_report.json (tệp tương ứng ở gốc ZIP).
- Kiểm tra SHA-256 nguồn/prior, khóa ghép, metadata, NFC, token/số/LF/CR/ngoặc và khoảng trắng từng dòng. Hợp nhất bằng merge_cp019.py, so byte thành công. 39 vị trí cần xác minh runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 35 đoạn Nhật deferred cũ, 1.922 map/gimmick cần rà cơ chế, 15 hint cần ngữ cảnh. CP020 ưu tiên các event ev05–ev15 và phần còn lại của event trước khi xử lý nhóm mg04. Không dịch lại 13.841 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP018 overlay SHA-256 56069898b61c0850e0795331d14d3be074f2562fbfa1f6565a788236e64f46e0.

```sh
python tools/merge_cp019.py SOURCE CP018_combined_overlay.jsonl translations/CP019_patch.jsonl.xz.b64 out/CP019_combined_overlay.jsonl
```

Patch explicit 255 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw a17ccc5a5b42061c6070b1224e81cb277e6bd49f18abf62aaae75ff5d58d0432. Overlay 13.841 hàng SHA-256 63c7e5e99a71faad1004b3d8418d3b6136d52d4677756ee5dcc0e1106280f2b4. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV, cặp đối chiếu và công cụ. Công cụ ở gốc ZIP. Không chứa ROM.
