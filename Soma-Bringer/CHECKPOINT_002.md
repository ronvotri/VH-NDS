# CP002 — 2026-12-02
- Dịch liên tục 298 ứng viên scenario (data/cf/scda.sd, offset 510680–557071, gồm 58 nhãn tên/người nói/thông tin; còn 240 dòng nội dung). Đọc trực tiếp analysis/candidate_translation.jsonl từ ZIP bàn giao. Không thay raw source/metadata.
- CP002 là overlay ưu tiên cao hơn DRAFT_SCENE_000.jsonl nếu trùng khóa; trùng 12 mục, thêm 286 khóa mới. CP001 menu vẫn giữ nguyên.
- Tổng cộng 521 menu + 298 scenario = 819 khóa đã xử lý (không cộng 12 mẫu CP000 bị trùng; 14 menu keep_original; 838 credits không dịch). Không phải tỷ lệ toàn game.
- Kiểm tra tĩnh: đối chiếu danh sách offset đầy đủ và chữ ký tag/placeholder/xuống dòng trích từ nguồn, 298/298 khớp; Unicode NFC. JSONL chỉ lưu resource/group/offset/translation_vi/status; candidate vẫn chưa xác minh parser/speaker/runtime, tất cả draft_needs_context.
- Cảnh: Millers/Welt ngủ quên, tập hợp Đại đội 7, điều tra Visitor, kết nối Soma Cage, sự cố kén, NPC thành phố và hướng dẫn hệ thống. Giữ English cho tên/skill, Gen Z vừa phải.
- Tên phụ chưa có đối chiếu tiếng Anh: Ishtar Minas, Andrea, Pluto, Detaché, Alcass, Chim-A, Chim-D, Chimpani, Rinel Temple; đều tạm. Miếu cổ (ホコラ), Gate, Soma Gate dùng tạm theo chức năng, chưa kiểm chứng tên patch EN. Rà cách xưng hô khi có speaker mapping. Chưa test font và hiển thị trong ROM.
- Tiếp từ offset 557164, tránh dịch trùng 510680–557071. Không chờ công cụ chèn ROM để dịch.
