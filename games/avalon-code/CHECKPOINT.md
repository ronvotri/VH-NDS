# CP028 — Avalon Code USA — Final Polish 01 (03/12/2026)

CP027 đã đồng bộ commit 7bea20c058c2b34d07ff0f876b56240543b40206. Xác minh nguồn, overlay và retained index trước khi làm.

- Rà 72 mục pending, dịch 23 đoạn Nhật, giữ 3 ký hiệu gimmick, còn 46 mục cần xác minh. Rà 1.922 bản dịch map/gimmick CP002 và 15 hint CP003, sửa 340 ID, giữ 1.597 ID đã có bản dịch. Rà theo từng nhóm chức năng và khóa, không thay toàn cục theo source. Tổng 16.982 đoạn có bản dịch/31.208; 14.180 giữ nguyên, 46 pending. Tỷ lệ điều chỉnh 99,73% (16.982/17.028), không phải tỷ lệ hoàn thành bản chơi được.
- 46 pending: 28 nhãn trang bị, 12 chuỗi debug Nhật chưa chứng minh không dùng, 4 câu ヒョウ, 1 gợi ý Mieli, 1 câu sister. Xem CP028_remaining_pending.jsonl (trong ZIP) và CP028_LANGUAGE_NOTES.md. 550 dòng QA map/gimmick/hint có ghi chú runtime theo 5 nhóm. Không tự sửa cơ chế hoặc gán người nói thiếu căn cứ.
- Kiểm định khóa ghép, SHA-256, metadata/source, NFC, token, Code, số, dấu, LF/CR, khoảng trắng, bản dịch trước sửa; merge_cp028.py tái tạo khớp byte, --full xuất đủ 31.208 đoạn. Chưa kiểm thử font, importer/rebuild, ROM. CP029 rà toàn bộ markup, ký tự và nội dung EN/JP còn sót, gom ghi chú runtime và bàn giao kỹ thuật.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP027 overlay SHA-256 fa8416291052ad6a5b87d818b049a56e37b3b8621b2dfa7cfba9071dbf7c34f9.

```sh
python merge_cp028.py SOURCE CP027_combined_overlay.jsonl CP028_patch.jsonl.xz.b64 out/CP028_combined_overlay.jsonl
```

Patch 363 hàng [basename, ordinal, record_index, message_id, segment_index, previous_translation_vi_or_null, translation_vi], SHA-256 raw a7e84866df9637b5c47dd97d02cd1f22bea48c2458e8493aa4b7888f88960879. Overlay 16.982 hàng SHA-256 b8f7106de92132b4520bdeeee1da41a3ff5dd7888d7eb2082c1230d74a21ea18. Thêm --full để xuất template đầy đủ. ZIP gồm overlay, patch, corrections, ledger, retained index, danh sách pending, report, TSV, rule QA và công cụ. build_cp028.py nhận bốn đối số nguồn, overlay CP027, retained index CP027, CP002_translations.jsonl. Không chứa ROM.
