# CP000 — Thiết lập dự án Avalon Code USA (02/12/2026)

Nguồn: Avalon_Code_USA_Ban_Giao_Viet_Hoa.zip và Avalon_Code_USA_Doc_Truoc.md do người dùng cung cấp. ZIP 16 file, sha256sum -c xác nhận 15/15 mục. Không chứa ROM.
- ROM đích: YOGE rev 0, 134217728 byte; SHA-256 c45e5df17c006268506af0371d0c811048e118220e9297967a1e283c6c65deb9.
- Kiểm kê template: 31208 đoạn, 31208 khóa ghép khác nhau, 11659 chuỗi source khác nhau (kể cả trống), 894 đoạn rỗng hoặc chỉ khoảng trắng, 0 translation_vi không rỗng. 27433 record từ báo cáo bàn giao. 17196 đoạn trong 290 resource scenario có text; 60 dạng nhãn speaker đứng riêng.
- 868 lần ^character1^, 6 ^SCC00^, 6 ^SCC01^; mỗi %SCC0% đến %SCC3% xuất hiện 1 lần trong template.
- Đã tạo bộ quy chuẩn tiếng Việt Gen Z có tiết chế, ma trận quan hệ/xưng hô, glossary seed bám tên USA. Chưa khóa ngôi xưng tất cả scene; đọc nguồn theo từng batch. Đây là quyết định biên tập ban đầu, có thể chỉnh theo ngữ cảnh.
- Không tải toàn bộ bản trích text gốc, ROM, hay file nhị phân lên nhánh public ở CP000. Giữ ZIP gốc bên người dùng làm nguồn. Chỉ commit quy chuẩn và checkpoint.
- 0 đoạn dịch được nhập ở CP000; chưa có patch, font, importer, SSAM/rebuild, no-op ROM hoặc emulator QA.
- Bước kế: đọc PROMPT_CLOUD.md gốc; dùng ROM đúng hash để thực hiện pilot font + 5–10 đoạn và validator, hoặc nếu chưa có ROM thì dịch thử ngôn ngữ riêng, ghi rõ chưa test runtime. Sau khi pilot qua, chia batch theo resource và scene, khóa glossary theo nguồn, chỉ ghi vào trường translation_vi. Giữ 147 MSDA rỗng và 13 FAT slot không tên khi làm kỹ thuật.
- Nhánh: avalon-code, thư mục games/avalon-code. Không sửa main hoặc dự án khác.
