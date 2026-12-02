# CP010 — Avalon Code USA — Nanai, Haochy, Helen và Fana (03/12/2026)

Đọc AGENTS.md cấp repo, AGENTS.md của Avalon Code, ma trận nhân vật và glossary. CP009 đã đồng bộ commit d930b03f5c2ca100c446712d389b6e83cbc1a068.

- 836 đoạn mới (698 chuỗi nguồn khác nhau), đọc 1.231 đoạn ở fm02_11,12,13,15,16,17,18,19,20. 395 đoạn giữ nguyên, không có mục deferred mới. Tổng 8.998/31.208 đoạn có bản dịch (28,83%); chưa phải tỷ lệ hoàn thiện runtime.
- Dịch theo cảnh: Nanai thú nhận chuyện Ellie/Olly/Anwar, tìm Shadow Fang, Haochy và bom, Kamui, cảnh bắt giữ, Helen và Fana, bệnh tình/chữa khỏi Illness Code, đồ chơi gửi trẻ mồ côi, tình cảm, Francesca/Romaioni. 18 đoạn Nhật có bản dịch, giữ nguyên marker ●主人公● và cờ xác minh. Đối chiếu cảnh lặp và ghi bản dịch riêng từng ordinal, không nhân bản tự động. Xem docs/CP010_LANGUAGE_NOTES.md.
- Kiểm định hash nguồn/prior, khóa ghép, không chồng lấn, metadata, NFC, token/số/LF/CR/ký hiệu/ngoặc, fullwidth và marker Nhật. Hợp nhất bằng merge_cp010.py và cmp khớp byte. 25 dòng cần xác minh runtime. Không có ROM/font Việt đã test/importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 cần rà cơ chế, 15 hint CP003 cần ngữ cảnh, 25 đoạn Nhật cũ còn deferred. CP011 ưu tiên fm02_23_00.msd (520 đoạn), fm02_24_00.msd (239 đoạn) rồi các resource kế tiếp theo cảnh. Không dịch lại 8.998 khóa cũ, không ép quota.

## Tái tạo

Template gốc SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP009 overlay SHA-256 22ccc48fc93d99096a917501359015d86e81ba58a732d1f82c7cfee7d886c659.

```sh
python tools/merge_cp010.py SOURCE CP009_combined_overlay.jsonl translations/CP010_patch.jsonl.xz.b64 out/CP010_combined_overlay.jsonl
```

Patch explicit 836 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], SHA-256 raw ef9c51a224714c62d2747f3f99c0bef7720dc3f4338aada2a5efb97d2e2b73e8. Overlay 8.998 hàng SHA-256 9db1e56d95755bd48da422201802916487ebc1abfb90f0e08dccd0d1c9aac882. Thêm --full để xuất template đầy đủ. ZIP có bản dịch tích lũy, bản mới, ledger, mục giữ nguyên/deferred, báo cáo và công cụ. Không chứa ROM.
