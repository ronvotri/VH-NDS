# CP005 — 02/12/2026 | Rhoan, hoa và các tuyến tình cảm

Đọc AGENTS.md cấp repo, games/avalon-code/AGENTS.md, CHARACTERS.md, GLOSSARY.md và ghi chú từng checkpoint. CP004 đã đồng bộ 4664813a6f8655cb650b06e8eea722ca0f4683d9. Tuân thủ sáu luật chung, không tự động nhân bản hội thoại, không ép quota.

- CP005 dịch 907 đoạn mới, 712 source khác nhau, đọc 1.309 đoạn trong fm01_03_00.msd (806 nguồn, 578 dịch) và fm01_08_00.msd (503 nguồn, 329 dịch); 392 giữ nguyên nhãn/tên/ký hiệu, 10 tiếng Nhật chờ xác minh. Không sửa 4.446 bản dịch CP001–004.
- Tổng 5.353/31.208 đoạn có bản dịch (17,15%); không coi là tỷ lệ hoàn thiện runtime. Dịch theo ordinal/khóa ghép, đọc toàn bộ hai resource; đối chiếu thủ công lời Rex về giàu nghèo với fm01_05 CP004. Đã dịch các ý nghĩa 30 loài hoa, nhiệm vụ mua bán và các phân cảnh tình cảm. Xem docs/CP005_LANGUAGE_NOTES.md.
- Đã kiểm tra hash template và overlay CP004, tính duy nhất khóa ghép, không chồng ID, NFC, token/số/LF/ngoặc/ký hiệu đã biết. Tái tạo overlay bằng merge_cp005.py và cmp khớp byte. Chưa test font, runtime, importer/rebuild.
- Backlog: 1.922 map/gimmick CP002 chưa rà cơ chế; 15 hint CP003 needs-context; 21 đoạn Nhật cộng dồn chờ xác minh. Không tính bản giữ nguyên hoặc QA cũ thành dịch mới.

## Tái tạo
Template SHA-256 7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b; CP004 overlay SHA-256 ec97994b76c27dbf31ac00e01733ac4c2826b0143feccc6d3dbd25969af0717d.
```sh
python tools/merge_cp005.py SOURCE CP004_combined_overlay.jsonl translations/CP005_patch.jsonl.xz.b64 out/CP005_combined_overlay.jsonl
```
Patch 907 hàng [basename, ordinal, record_index, message_id, segment_index, translation_vi], hash raw 8f29cd8de9415a476025d936a372504681a7bfe6f5ed8df2089813f2861650c0. Output 5.353 dòng SHA-256 b9d46b0d904da47a95d29395d752ea9f1eaa40730fc63466a2fd85ba7f5a7cec. Thêm --full để xuất template đầy đủ. ZIP CP005 có overlay tích lũy, dữ liệu mới, ledger, báo cáo và công cụ. Không chứa ROM.

## CP006
Tiếp fm01_09_00.msd (656 đoạn nguồn), sau đó fm01_10_00.msd (923) và fm01_12_00.msd (516) theo cảnh; 5.353 khóa đã dịch không dịch lại. Ưu tiên rà map/gimmick CP002 và hint 350xxxx/341xxxx khi có căn cứ, không tuyên bố PASS runtime. Codex cần ROM đúng hash và pilot font/importer theo PROMPT_CLOUD.md.
