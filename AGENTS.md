# Quy chuẩn chung Việt hóa NDS — Votri Valley

Áp dụng cho mọi dự án Việt hóa trong repository VH-NDS. Đọc file này cùng AGENTS.md, ma trận nhân vật, glossary và checkpoint riêng của game trước khi làm việc. Mỗi game giữ thư mục, dữ liệu, văn phong và tiến độ độc lập.

## Sáu luật bắt buộc

- **Hội thoại:** đọc cả cảnh, xác định người nói, người nghe, quan hệ và diễn biến trước khi dịch. Không tự động nhân bản thoại.
- **Ngôi xưng:** bám ma trận nhân vật nhưng linh hoạt theo sự phát triển tình cảm và cốt truyện.
- **Gen Z:** có duyên, đúng tính cách, không nhét tiếng lóng vào mọi câu. Điều chỉnh mức độ theo nguyên tác và hướng dẫn riêng từng game; không biến cảnh nghiêm túc thành trò đùa.
- **Thuật ngữ:** mặc định giữ tên Skill, Item, Code, nhân vật và địa danh bằng tiếng Anh như đã thống nhất. Dùng chính tả chính thức của phiên bản nguồn. Ngoại lệ chỉ khi người dùng đã duyệt quy ước riêng (ví dụ tên Việt chính thức đã chốt). Không tự sửa những bản dịch đã được duyệt chỉ vì quy tắc mặc định này.
- **Chuỗi lặp:** chỉ dùng chung bản dịch khi đã đối chiếu và xác nhận cùng chức năng, ý nghĩa, ngữ cảnh. UI hệ thống có thể dùng chung; hội thoại thì phải xét riêng. Không lấy chuỗi nguồn/ID giống nhau làm chứng cứ đủ.
- **Kiểm định:** kiểm tra ngữ nghĩa, văn phong và ngôi xưng, không chỉ kiểm tra ID và placeholder.

## Thực hiện và nghiệm thu
- Ưu tiên chất lượng; tăng khối lượng bằng cách xử lý nhiều cảnh và đọc kỹ nguồn trong mỗi phiên, không nhân bản để tăng số lượng. Không đặt chỉ tiêu cứng làm lý do bỏ qua QA.
- Không tự suy diễn giới tính, tuổi, quan hệ hay danh tính khi nguồn không đủ rõ. Ghi ID và lý do cần ngữ cảnh; tiếp tục phần có đủ căn cứ.
- Bảo toàn khóa định danh, thứ tự, nguồn, metadata, placeholder, tag, escape và mã điều khiển. Không ghi đè dữ liệu đã khóa. Giữ đúng encoding, không cắt chữ hoặc bỏ dấu Việt để ép vừa.
- Giữ đầy đủ ý, phủ định, số liệu, điều kiện, tác dụng và mức độ chắc chắn. Cảnh nghiêm túc giữ nguyên cảm xúc; UI ngắn gọn nhưng đủ chức năng.
- Rà lại bản dịch theo cụm với nguyên văn. Phân biệt bản dịch nháp, đã rà ngữ cảnh, đã kiểm định cấu trúc và đã test trong game. Chỉ báo PASS khi thật sự kiểm tra. Đếm riêng chuỗi khác nhau, ID dịch mới, ID đã rà, giữ nguyên, chờ ngữ cảnh và ID sửa lại; không tính trùng.
- Không đưa ROM thương mại lên repo. Không sửa dự án khác, merge hay force-push nếu không có yêu cầu. Giữ nguồn và bản dịch đối chiếu, ghi checkpoint rõ ràng.
- Quy tắc riêng từng game có thể cụ thể hóa văn phong, tên gọi và ngoại lệ người dùng duyệt; không được hạ thấp yêu cầu rà ngữ cảnh, bảo toàn dữ liệu và kiểm định ở trên.

Cập nhật theo yêu cầu người dùng ngày 02/12/2026.
