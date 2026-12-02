# CP001 — Menu / đội hình / hệ thống / hướng dẫn
Ngày 2026-12-02. Nguồn Soma_Bringer_Japan_Ban_Giao_Viet_Hoa.zip, ROM YBSJ rev0. SHA-256 nguồn ROM db97954685e09b3814a5d048c4460779ecfee58a0389e62f59abc22f55cd171f.
18/18 checksum gói nguồn được kiểm tra lại.
- 369 menutxt + 121 soltxt + 11 systxt + 20 tutotxt = 521 bản ghi đã xử lý. 838 credit giữ nguyên, không đưa vào overlay.
- 433 translated_draft; 74 draft_needs_context; 14 keep_original.
- Kiểm tra tĩnh: khóa resource/index đủ và liên tục theo mỗi resource; thứ tự tag <...>, placeholder %s/%d, LF/CR/TAB khớp chữ ký trích từ nguồn, Unicode NFC. Không thay metadata hoặc byte nguồn. Chưa kiểm thử hiển thị/font/chèn ROM.
- Overlay JSONL chỉ chứa resource, index, translation_vi, status. Hợp nhất theo (resource,index) vào menu_translation.jsonl nguồn, không sửa các trường khác. Không coi keep_original là câu dịch mới.
- Các mục draft_needs_context: câu ghép runtime, thuật ngữ kỹ thuật chưa xác minh, tên Form và skill EN cần đối chiếu bản EN cộng đồng. Tên các skill từ tutorial 10–14 là English đề xuất nếu chưa có trong glossary CP000, chưa khóa; giữ thống nhất khi dịch tiếp.
- CP000 12 mẫu thoại giữ nguyên, chưa tính vào tổng menu. Chuỗi ứng viên 13356 chưa xử lý toàn bộ. Ưu tiên dịch hội thoại theo cảnh tiếp, không chờ công cụ chèn ROM.
