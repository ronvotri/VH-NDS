# CP022 — Avalon Code USA — Vũ khí, quái vật và công thức (03/12/2026)

CP021 đã đồng bộ commit c8532cb83bf94947ca2eee5c87921ea813db12cc. Xác minh SHA-256 nguồn và overlay trước khi dịch.

- 195 ID mới, 195 chuỗi nguồn khác nhau, 38.303 ký tự nguồn / 38.373 ký tự đích, đọc 345 đoạn thuộc 18 resource. 65 hồ sơ vũ khí, 78 hồ sơ quái, 52 hướng dẫn tạo trang bị; giữ nguyên 150 công thức thuần Code. Không ghi đè 14.434 bản dịch cũ. Tổng 14.629/31.208 (46,88%), không phải tỷ lệ bản chơi được.
- Giữ tên Item/Skill/Monster, ATK, Critical, DEF, MP, tên Code, điểm yếu/kháng/miễn nhiễm, điều kiện đặc biệt, danh hiệu và số lượng công thức. Mô tả viết riêng theo từng hồ sơ; mẫu dùng chung chỉ với trường cùng chức năng. Giữ dị biệt nguồn FIR, Effect@ và [Blob】. Xem docs/CP022_LANGUAGE_NOTES.md và reports/CP022_report.json (tương ứng ở gốc ZIP).
- Kiểm định khóa ghép, metadata, NFC, token, Code, tên, chỉ số, danh hiệu, xuống dòng và khoảng trắng; tái tạo bằng merge_cp022.py, so byte thành công. 50 ghi chú runtime/thuật ngữ. Chưa test ROM/font/importer/rebuild.
- Backlog: 39 đoạn Nhật deferred, 1.922 map/gimmick cần rà cơ chế, 15 hint cần ngữ cảnh. CP023 ưu tiên Book map descriptions theo địa điểm (không dịch tên riêng và Code) và UI hệ thống, sau đó Spirit hint/New World/minigame. Rà lại tiến độ theo nội dung thực sự cần dịch; không tính mã và tên định danh thành bản dịch mới. Không dịch lại 14.629 khóa cũ.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP021 overlay SHA-256 d7f53ed719987b8e5fd93ed404a5f720c73d22ea6335d529237a4e04e8e423d9.

```sh
python tools/merge_cp022.py SOURCE CP021_combined_overlay.jsonl translations/CP022_patch.jsonl.xz.b64 out/CP022_combined_overlay.jsonl
```

Patch explicit 195 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw 259dd89875f4ab2db9bd1d760b1e88ae59729e5a9aa1ba49563fc13e2abb181c. Overlay 14.629 hàng SHA-256 c18681de80439519869dcc6557b6ae1518ffa0bc2926e5009a5edf93f531b770. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, công thức giữ nguyên, báo cáo, bảng biên tập, công cụ và README. Không chứa ROM.
