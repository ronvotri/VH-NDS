# CP024 — Avalon Code USA — Lời bốn Spirit (03/12/2026)

CP023 đã đồng bộ commit 92f3f9aecbd404b001ee6cccef894b459d519e1d. Xác minh SHA-256 nguồn và overlay trước khi dịch.

- 957 ID mới (690 chuỗi nguồn khác nhau), đọc 970 đoạn trong 5 resource Spirit. 13 giữ nguyên (5 tiếng ngáp, 8 dấu câu), không deferred mới, không ghi đè 15.039 khóa cũ. Tổng 15.996/31.208 đoạn có bản dịch (51,26%).
- Index giữ nguyên tích lũy 13.647 mục, còn 1.565 mục chưa phân loại/chờ xử lý; tỷ lệ tạm điều chỉnh 15.996/17.561 (91,09%). Không phải tỷ lệ hoàn thành bản chơi được. Xem CP024_LANGUAGE_NOTES.md và CP024_report.json.
- Rempo/Mieli tớ–cậu; Neaki/Ur tôi–cậu. 315 quyết định đối chiếu có phạm vi, gồm 186 cặp Neaki và 43 nhóm hướng dẫn. Giữ các dị biệt phong ấn/giải phong ấn, attacking/capturing, MP markup và dấu câu. Không tái sử dụng toàn cục theo source.
- Kiểm định khóa ghép, metadata, NFC, token, Code, LF/CR, số và khoảng trắng; merge_cp024.py tái tạo khớp từng byte. 18 nhóm ghi chú runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật, 1.922 map/gimmick, 15 hint, 28 nhãn trang bị cần xác minh. CP025 ưu tiên 568 hint chưa xử lý, rồi minigame/New World. Không dịch lại 15.996 khóa cũ.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP023 overlay SHA-256 f66ff24d3408878cbf95f33382748ff93791a7ed651883b20d5d3f8c8b1ce445.

```sh
python merge_cp024.py SOURCE CP023_combined_overlay.jsonl CP024_patch.jsonl.xz.b64 out/CP024_combined_overlay.jsonl
```

Patch explicit 957 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw f4e9e7c82c108c02cb9e298cc6b90a367a63782ad6245f6d8f0dda3302efd9c7. Overlay 15.996 hàng SHA-256 b8aa39becd272e28320c2d3dcfe455c820241ca8a194aa6342df047af06139d8. Thêm --full để xuất template đầy đủ. ZIP gồm overlay, patch, ledger, index, ghi chú, report, bảng biên tập và công cụ. build_cp024.py dùng cây thư mục CP023 và nguồn gốc; merge_cp024.py độc lập. Không chứa ROM.
