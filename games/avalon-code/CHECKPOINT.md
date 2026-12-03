# CP026 — Avalon Code USA — Minigame (03/12/2026)

CP025 đã đồng bộ commit 02d67f79b97182f10af42e8c91132db08305799a. Xác minh SHA-256 nguồn, overlay và retained index trước khi dịch.

- Rà toàn bộ 513 mục trong 3 resource minigame. 269 ID dịch mới (260 chuỗi nguồn khác nhau), 244 giữ nguyên, 0 deferred mới; không ghi đè 16.315 khóa cũ. Tổng 16.584/31.208 đoạn có bản dịch (53,14%).
- 100 câu đố, 340 đáp án, 7 lời dẫn/kết quả Georg; 40 lời tìm Romaioni/Francesca; 21 lời ghép thẻ Zeno-9. Giữ thứ tự đáp án, mức sao, các tên/distractor, mã Code, số cược và điều kiện thắng thua. Sáu cặp lời cược/hỏi chơi tiếp đối chiếu theo chức năng. Xem docs/CP026_LANGUAGE_NOTES.md và reports/CP026_report.json.
- Index giữ nguyên tích lũy 14.139 mục; còn 485 mục chưa phân loại/chờ xử lý. Tỷ lệ tạm điều chỉnh 16.584/17.069 (97,16%). Không phải tỷ lệ hoàn thành bản chơi được.
- Kiểm định khóa ghép, metadata, NFC, token, Code, LF/CR, số, khoảng trắng và sao; merge_cp026.py tái tạo khớp từng byte, --full xuất đủ 31.208 đoạn. 26 ghi chú runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật, 1.922 map/gimmick, 15 hint, 28 nhãn trang bị và một gợi ý Mieli. CP027 ưu tiên 414 mục New World, sau đó 71 mục pending khác. Không dịch lại 16.584 khóa cũ.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP025 overlay SHA-256 23696f9fca86efd27b6ba438fae824d5a4a5a16ce6209573b708882610b9388f.

```sh
python merge_cp026.py SOURCE CP025_combined_overlay.jsonl CP026_patch.jsonl.xz.b64 out/CP026_combined_overlay.jsonl
```

Patch explicit 269 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw f3fa90a1ffd54c21eea0f54075c88dc7c0834be93fe6d2d1e1d2ffb9c7ddd754. Overlay 16.584 hàng SHA-256 63208aa8b0de70ff2db8bb5262953d09dc598d487ba568341ec2b2f9c1b923eb. Thêm --full để xuất template đầy đủ. ZIP gồm overlay, patch, ledger, index, ghi chú, report, TSV và công cụ. build_cp026.py nhận ba đối số nguồn, overlay CP025, retained index CP025. Không chứa ROM.
