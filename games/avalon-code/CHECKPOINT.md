# CP029 — Avalon Code USA — Final Polish 02 / Bàn giao Codex (03/12/2026)

CP028 đã đồng bộ commit dab30f8c920c494b8f46bc49017886e6ddee762c. CP029 thêm một bản dịch liên từ ở danh sách Four Great Schools và sửa ba khoảng trắng cuối dòng trong hint 3401638.

- Tổng 16.983 đoạn có bản dịch, 14.179 giữ nguyên, 46 pending, đủ 31.208 đoạn. Tỷ lệ điều chỉnh 99,73% (16.983/17.029), không phải tỷ lệ hoàn thành bản chơi được. Kiểm định toàn bộ overlay về khóa, metadata, source, NFC, token, Code, số, xuống dòng, padding và ký hiệu. Không phát hiện văn bản Nhật còn sót trong overlay đã dịch ngoài marker bảo vệ; quét EN là heuristic.
- Bộ ZIP handoff riêng gồm template/source, overlay, retained/pending index, 27.433 record plan, 90 ký tự Việt dùng trong font inventory, 69 ứng viên markup, 1.029 ứng viên layout theo độ dài ký tự, 1.197 ghi chú runtime tích lũy và hướng dẫn Codex. No-op payload khớp raw_hex 27.433/27.433; round-trip UTF-16LE đích 27.433/27.433. 14.176 record đổi payload, chênh +28.716 byte, không phải kích thước ROM. Chưa có ROM, importer/rebuild, font mới, patch hay test runtime. Không gọi đây là bản ROM chơi được.
- 46 pending: 28 nhãn trang bị, 12 chuỗi Nhật nghi debug, 4 câu ヒョウ, 1 gợi ý Mieli, 1 sister. Giữ source cho đến khi xác minh. Xem docs/CP029_LANGUAGE_NOTES.md, reports/CP029_report.json và docs/PROMPT_CODEX.txt. Codex tiếp từ bước kỹ thuật, không dịch lại CP001–029.

## Tái tạo overlay

Template SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP028 overlay SHA-256 b8f7106de92132b4520bdeeee1da41a3ff5dd7888d7eb2082c1230d74a21ea18.

```sh
python tools/merge_cp029.py SOURCE CP028_combined_overlay.jsonl translations/CP029_patch.jsonl.xz.b64 out/CP029_combined_overlay.jsonl
```

Patch 4 hàng explicit, raw SHA-256 2b52f8447f6d3397956e6ad917e716ba9bd4fdaca6190704c4c96720f688c23b. Overlay SHA-256 cb3667e16fba076883e4711118be32e2819150a873c677642800fe50dc4b8540. --full xuất template đầy đủ. Trong ZIP dùng translation/ thay vì translations/ và xem README.md để chạy verify_handoff.py. Không chứa ROM.
