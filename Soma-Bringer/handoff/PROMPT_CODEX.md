# PROMPT CODEX — Soma Bringer (Japan), CP018 FINAL POLISH

Tiếp quản dự án Việt hóa Soma Bringer Nintendo DS của Votri Valley.
Repository: https://github.com/ronvotri/VH-NDS
Nhánh: soma-bringer
Thư mục: Soma-Bringer/
Checkpoint: CP018-FINAL-POLISH
Dữ liệu xác minh tại commit d6d0389430ccdd30e13724014afa17982d0bee92; đọc HEAD hiện tại để lấy manifest và checkpoint mới nhất.

## 1. Đọc trước và bảo toàn dữ liệu
- Đọc CHECKPOINT_018.md, handoff/MANIFEST.json, CHARACTER_MATRIX.md (v1.1), STYLE_GUIDE.md, GLOSSARY.tsv, toàn bộ handoff/audit/ và tài liệu BAN_GIAO_KY_THUAT.md, QA_CHECKLIST.md, VERIFICATION.md trong ZIP nguồn người dùng đã cung cấp.
- Xác minh SHA-256 ZIP, hai file JSONL nguồn và ROM theo manifest. ROM gốc YBSJ rev0, 134217728 byte. ZIP không chứa ROM. Nếu ROM chưa có, hoàn thiện các bước kiểm tra tĩnh có thể làm trước, không tự chọn bản khác.
- Chỉ dùng 10 file handoff/canonical/ theo manifest. Không glob translations/ hoặc DRAFT_SCENE_000.jsonl cùng canonical. Bản canonical chứa 4 sửa ngôn ngữ mới hơn các batch lịch sử. Các cột origin_overlay, editorial_revision là metadata bàn giao.
- Đọc 354 review keys nhưng giữ nguyên raw bytes; 100 gợi ý conditional là tập con, chưa được nhập. 838 credits giữ nguyên. Không suy diễn ký tự rời là rác. 89 ứng viên chú thích ngoặc tiếng Nhật được giữ đến khi hiểu renderer. Các tên EN provisional cần kiểm chứng bằng nguồn/hiển thị, không sửa hàng loạt.

## 2. Kiểm tra trước khi build
- Join structured menu theo (resource,index), candidate theo (resource,group,offset), offset PACK tương đối thành viên giải nén. Kiểm tra tập khóa bằng đối sánh trực tiếp với hai JSONL nguồn: 13523 canonical + 354 review = 13877 (không gồm credits). Không khóa trùng/thừa/thiếu; 13342 draft và 181 keep_original.
- Với keep_original, review, credits, dùng raw_hex và padding_hex gốc khi giữ nguyên; không encode lại từ Unicode. 24 candidate CP932 không roundtrip đều nằm trong review.
- So sánh chính xác từng chuỗi control token, literal CR/LF/TAB, printf đủ flags/width, biến và tag. Phân biệt dấu phần trăm trong văn bản với printf; xem ngoại lệ trong manifest. Kiểm tra tag scope, ngoặc/ruby, số gameplay, chức danh và ngôi xưng theo cảnh. Chỉ sửa câu thực sự sai, ghi lại ID và lý do. Không coi draft_needs_context là approved runtime.
- Kiểm tra không bỏ sót chuỗi trong scanner heuristic, script refs, đồ họa title/UI và các đoạn ASCII không được trích; bổ sung bằng parser có chứng cứ. Không tự gọi 97,45% là phần trăm toàn ROM.

## 3. Kỹ thuật ưu tiên
1. Chạy inspector gốc trên ROM sạch và tái lập hash/manifests. Khảo sát hai lớp ROM và giữ 8 FAT slot ngoài không có tên, ARM/overlay/loader, không phá vùng chưa hiểu. No-op rebuild ROM ngoài phải boot.
2. Xây font/remap DFN tiếng Việt NFC, xác minh glyph metrics/bit order, mapping đối xứng, từ chối ký tự không hỗ trợ, không đè icon/glyph Nhật còn dùng. Không ghi thẳng UTF-8 vào CP932. Kiểm tra dấu kép, Đ/đ và chiều rộng chữ.
3. Làm thử importer menu pointer u16 (giữ index, count, padding, giới hạn 65535) và vài câu hội thoại, kiểm tra no-op hash, readback và screenshot/emulator trước khi mở rộng.
4. Parse STAP/scda.sd/schead.sh và message/speaker/reference; parse DATE/DAPA/CODA/TAEQ và PACK 39 members, layout pool và DAT menu chưa rõ. Không dùng offset scanner làm pointer importer. Giữ DAD trailer, các stream mode chưa hiểu và phần đuôi layout.img.
5. Thử rebuild bản đầy đủ, kiểm tra game boot, font, menu, quest, tutorial, dictionary, chiến đấu, lựa chọn, save/load và multiplayer. So sánh nhiều cảnh với nguồn, đặc biệt tag màu, xuống dòng, ruby, icon và số gameplay. Thử EX, màn hình hẹp và tên dài.
6. Chỉ phát hành patch khi có test thực tế, có hash ROM đầu vào/đầu ra, hướng dẫn, log và bằng chứng. Không đưa ROM gốc lên GitHub. Không force-push hoặc thay main; tạo nhánh kỹ thuật riêng nếu cần, cập nhật checkpoint rõ ràng.

## 4. Bàn giao tiếp
Tự thực hiện các bước khả thi, không chỉ viết kế hoạch. Cập nhật GitHub sau các mốc kiểm chứng. Báo cáo số chuỗi importer xử lý được, các khóa chưa parse, font QA, lỗi và bằng chứng test. Nếu cần thêm ROM, tool hoặc môi trường giả lập, ghi rõ blocker, không công bố bản chơi được khi chưa có kiểm thử. Giữ quy ước tiếng Việt tự nhiên có duyên, nghiêm túc theo cảnh, Skill/Item/tên riêng EN, xưng hô theo ma trận.
