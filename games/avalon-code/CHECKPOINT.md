# CP023 — Avalon Code USA — Bản đồ, School và UI (03/12/2026)

CP022 đã đồng bộ commit 94506ced64d7c36d45ccac559e366ad6050e9390. Xác minh SHA-256 nguồn và overlay trước khi dịch.

- 410 ID mới (317 chuỗi nguồn khác nhau, 37.325 ký tự nguồn): 240 mô tả địa điểm, 70 thông báo School, 100 UI/cửa hàng/hướng dẫn. 7.630 mục giữ nguyên, 28 nhãn trang bị pending; 1.902 bản dịch cũ trong phạm vi không ghi đè. Tổng 15.039/31.208 (48,19%).
- Rà ledger cũ, xác minh khóa ghép và source, tổng 13.634 mục giữ nguyên được ghi nhận; còn 2.535 đoạn chưa phân loại/chờ xử lý. Tỷ lệ văn bản theo mẫu số tạm 15.039/17.574 (85,58%); chưa phải tỷ lệ hoàn thành hoặc bản chơi được. Index giữ nguyên tích lũy và ledger đầy đủ trong ZIP.
- Giữ tên Skill, Item, Code, địa danh, chỉ số và mã; 33 ghi chú runtime. Kiểm tra khóa ghép, metadata, NFC, token, Code, LF/CR, số, xuống dòng/khoảng trắng; merge_cp023.py tái tạo khớp từng byte. Dòng MP trong ngoặc định danh tạm giữ EN. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật deferred, 1.922 map/gimmick cần rà cơ chế, 15 hint cần ngữ cảnh, 28 nhãn trang bị cần xác minh. CP024 ưu tiên 5 resource lời Spirit, sau đó các hint còn lại, New World và minigame. Không dịch lại 15.039 khóa cũ.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP022 overlay SHA-256 c18681de80439519869dcc6557b6ae1518ffa0bc2926e5009a5edf93f531b770.

```sh
python merge_cp023.py SOURCE CP022_combined_overlay.jsonl CP023_patch.jsonl.xz.b64 out/CP023_combined_overlay.jsonl
```

Patch explicit 410 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 0fc27015b4a2169494eb0c71916839eb64ab7d64c05f308ace10bc07c7614a24. Overlay 15.039 hàng SHA-256 f66ff24d3408878cbf95f33382748ff93791a7ed651883b20d5d3f8c8b1ce445. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, index giữ nguyên, nhãn pending, báo cáo, TSV và công cụ. build_cp023.py là script biên tập dùng cây thư mục làm việc CP022/CP023 và ZIP cũ; merge_cp023.py là công cụ tái tạo độc lập. Không chứa ROM.
