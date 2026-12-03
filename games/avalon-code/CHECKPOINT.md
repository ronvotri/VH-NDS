# CP021 — Avalon Code USA — Hồ sơ NPC, lịch sử, Item và phụ kiện (03/12/2026)

CP020 đã đồng bộ commit 3148c1825bbddcda5490508b5bc087fcefe3a09c. Đọc quy chuẩn repo/game, ma trận nhân vật, glossary và nguồn; kiểm tra SHA-256 nguồn và overlay trước.

- 164 ID mới, 164 chuỗi nguồn khác nhau, 56.779 ký tự nguồn / 55.185 ký tự đích, toàn bộ 6 resource: 72 hồ sơ NPC, 28 lịch sử/thông báo, 30 Item, 34 phụ kiện. 218 khối riêng theo tiến trình nhân vật; chỉ dùng lại đoạn giống nhau trong cùng hồ sơ hoặc trường cùng chức năng. Không ghi đè 14.270 bản dịch cũ. Tổng 14.434/31.208 (46,25%), không phải tỷ lệ bản chơi được.
- Giữ danh hiệu Aspiration, tổ hợp Code, HP Recov, tên Item, địa danh, nhãn thời đại; các lỗi/tên không thống nhất nguồn được ghi chú riêng. Xem docs/CP021_LANGUAGE_NOTES.md và reports/CP021_report.json (tương ứng ở gốc ZIP).
- Kiểm định khóa ghép, metadata, NFC, token, Code, dấu hỏi, danh hiệu, số HP, địa điểm, xuống dòng/khoảng trắng và SHA-256. Tái tạo bằng merge_cp021.py, so byte thành công. 45 ghi chú runtime/thuật ngữ. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật deferred, 1.922 map/gimmick cần rà cơ chế, 15 hint cần ngữ cảnh. CP022 ưu tiên Book mô tả vũ khí, quái vật, công thức; sau đó UI, Spirit hint và minigame. Không dịch lại 14.434 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP020 overlay SHA-256 b8051e35020a97bd8d6a0f092d7fa8560f0e69a0e02846a905a87d3f9063d015.

```sh
python tools/merge_cp021.py SOURCE CP020_combined_overlay.jsonl translations/CP021_patch.jsonl.xz.b64 out/CP021_combined_overlay.jsonl
```

Patch explicit 164 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 3165154cde93f17821ae54df72ac13ada921548e4a1d4fb0b30d5a355cb364cf. Overlay 14.434 hàng SHA-256 d7f53ed719987b8e5fd93ed404a5f720c73d22ea6335d529237a4e04e8e423d9. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, báo cáo, TSV, khối hồ sơ, bảng trường và công cụ. Công cụ nằm ở gốc ZIP. Không chứa ROM.
