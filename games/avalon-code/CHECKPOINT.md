# CP018 — Avalon Code USA — Sa mạc, Anwar, Ellie và Olly (03/12/2026)

CP017 đã đồng bộ commit fc4759135b5787bb277b31438685ecaae5284e71. Đọc quy chuẩn repo/game, ma trận nhân vật, glossary và tài liệu bàn giao; xác minh SHA-256 nguồn và overlay trước.

- 658 ID có bản dịch mới (523 chuỗi nguồn khác nhau), đọc 928 đoạn trong 57 resource có text thuộc fm14–fm18. 268 giữ nguyên, 2 deferred mới; 12 đoạn Nhật đã dịch. 82 ID khớp source/ID/bản dịch trước, kiểm định 89 cặp trong batch và 47 biến thể từ bản trước; dịch từng ordinal, không tự động nhân bản. Không ghi đè 12.928 khóa cũ. Tổng 13.586/31.208 đoạn có bản dịch (43,53%); chưa phải tiến độ bản chơi được.
- Cảnh đầm lầy, Mieli/Volcano, ghi chú sa mạc, sinh vật lạ và Love Code, Ellie/Great Spear, Anwar, Olly/Southern Flight/Dancing Dagger, Desert Curse và Blunderbuss. Xem docs/CP018_LANGUAGE_NOTES.md và reports/CP018_report.json trên GitHub (tệp tương ứng ở gốc ZIP).
- Kiểm định SHA-256 nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ngoặc, khoảng trắng cuối từng dòng, dấu Nhật và cặp đối chiếu. Hợp nhất bằng merge_cp018.py; 60 vị trí cần xác minh runtime. Chưa test ROM/font/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 35 đoạn Nhật deferred (33 cũ + 2 mới). CP019 tiếp nhóm fm19 trở đi theo từng cảnh. Không dịch lại 13.586 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP017 overlay SHA-256 cd9f2eecf3593eb8b5549bc4710cadf5fc437d03d7fd2f1f4f6b0d07cf51611d.

```sh
python tools/merge_cp018.py SOURCE CP017_combined_overlay.jsonl translations/CP018_patch.jsonl.xz.b64 out/CP018_combined_overlay.jsonl
```

Patch explicit 658 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw e5aa329046e1b391e29085e9d2c723615cd4cf79d89a71dfe6dfa75bb8c21560. Overlay 13.586 hàng SHA-256 56069898b61c0850e0795331d14d3be074f2562fbfa1f6565a788236e64f46e0. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo, TSV biên tập, cặp đối chiếu và công cụ; công cụ nằm ở gốc ZIP. Không chứa ROM.
