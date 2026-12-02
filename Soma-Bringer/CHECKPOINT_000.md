# CP000 — 2026-12-02
Repo ronvotri/VH-NDS, branch soma-bringer, base main f53dc9395a0406eb1aa0f9bb3afd6afab5854dbd. YBSJ rev 0. Không thay đổi main.
Nguồn: Soma_Bringer_Japan_Ban_Giao_Viet_Hoa.zip, Soma_Bringer_Japan_Doc_Truoc.md. Giải nén, đọc hướng dẫn; sha256sum -c SHA256SUMS.txt: 18/18 OK. ROM chuẩn SHA-256 db97954685e09b3814a5d048c4460779ecfee58a0389e62f59abc22f55cd171f. Không có ROM đính kèm, chưa chạy emulator.
- 1359 bản ghi menu (838 credit, 369 menutxt, 121 soltxt, 11 systxt, 20 tutotxt): 5 bảng pointer no-op đã xác minh trong handoff, chưa có importer dịch.
- 13356 candidate (9641 scenario, 2202 database, 568 layout pool, 945 menu unresolved); 24 không CP932 roundtrip; chưa có parser speaker/reference, chưa biết tổng câu phải dịch.
- CHARACTER_MATRIX.md: 8 nhân vật chính, 56 cặp có hướng, 13 phụ; lựa chọn biên tập cần xác minh theo cảnh.
- STYLE_GUIDE.md; GLOSSARY.tsv: 132 mục seed, 16 tên skill, chưa đủ danh mục. Status nintendo/community/guide/project/provisional.
- DRAFT_SCENE_000.jsonl: 12 mẫu thoại, khóa resource/group/offset, kiểm tra tuần tự tag, %s/%d và LF/CR/TAB + NFC: 12/12 khớp. Overlay nháp, không phải importer, speaker chỉ là hint; chưa tính vào tiến độ hoàn tất.
- Không đổi source dump; giữ ZIP nguồn ở phía người dùng thay vì upload toàn bộ lên repo public. Chưa có patch/font/importer.
Tiếp: xem SomaTrans v1.4, DADTool v1.0, SomaFont v1.3, SomaEvent do DarthNemesis công bố tại https://gbatemp.net/threads/soma-bringer-open-translation.78947/ ; kiểm tra giấy phép, khả năng chạy và ROM phù hợp trước khi tái sử dụng. Codex ưu tiên font/remap, importer, parser, no-op/boot. Sau đó mở rộng glossary skill, phân loại candidate và dịch theo cảnh. Không suy speaker từ offset liền kề thành sự thật.
