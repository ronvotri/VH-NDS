# CP027 — Avalon Code USA — New World (03/12/2026)

CP026 đã đồng bộ commit 174dc553cc9d510c7497ff8154fb09641461350f. Xác minh SHA-256 nguồn, overlay và retained index trước khi dịch.

- Rà toàn bộ 414 mục New World. 375 ID dịch mới (374 chuỗi nguồn khác nhau), 38 giữ nguyên, 1 deferred mới; không ghi đè 16.584 khóa cũ. Tổng 16.959/31.208 đoạn có bản dịch (54,34%). 141 nhóm thoại đời thường, 56 nhóm lời kết, 3 UI và 36 nhãn.
- Đối chiếu giọng từng nhân vật với hồ sơ và nội dung; các thoại đời thường không có mapping speaker trực tiếp dùng ngôi xưng trung tính. Hoãn ID 650 segment 0 vì sister chưa rõ chị/em gái. Giữ ^character1^, tên riêng, Book of Prophecy, Code, ngoặc độc thoại và cấu trúc xuống dòng. Xem docs/CP027_LANGUAGE_NOTES.md và reports/CP027_report.json.
- Index giữ nguyên tích lũy 14.177 mục; còn 72 mục chưa phân loại/chờ xử lý. Tỷ lệ tạm điều chỉnh 16.959/17.031 (99,58%). Không phải tỷ lệ hoàn thành bản chơi được.
- Kiểm định khóa ghép, metadata, NFC, token, Code, LF/CR, số, khoảng trắng; merge_cp027.py tái tạo khớp từng byte, --full xuất đủ 31.208 đoạn. 22 ghi chú runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật, 28 nhãn trang bị, 3 ký hiệu gimmick, một gợi ý Mieli và một câu sister (72 mục trong CP027_remaining_pending.jsonl); 1.922 map/gimmick CP002 và 15 hint CP003 đã có bản dịch nhưng cần QA. CP028 ưu tiên xử lý 72 mục pending theo ngữ cảnh, sau đó rà QA cũ. Không dịch lại 16.959 khóa cũ nếu không có lý do cụ thể.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP026 overlay SHA-256 63208aa8b0de70ff2db8bb5262953d09dc598d487ba568341ec2b2f9c1b923eb.

```sh
python merge_cp027.py SOURCE CP026_combined_overlay.jsonl CP027_patch.jsonl.xz.b64 out/CP027_combined_overlay.jsonl
```

Patch explicit 375 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw c568d795d55bf25eef4360532adefd9673cc7bb4563db0fee31887fecad33c7b. Overlay 16.959 hàng SHA-256 fa8416291052ad6a5b87d818b049a56e37b3b8621b2dfa7cfba9071dbf7c34f9. Thêm --full để xuất template đầy đủ. ZIP gồm overlay, patch, ledger, index, danh sách pending, ghi chú, report, TSV và công cụ. build_cp027.py nhận ba đối số nguồn, overlay CP026, retained index CP026. Không chứa ROM.
