# CP002 — Rà lại phương pháp tái sử dụng ngữ cảnh

Ngày 02/12/2026. Theo yêu cầu người dùng, dừng cách lấy số lượng ID mở rộng làm chỉ tiêu. Đây là kiểm tra sơ bộ phương pháp, chưa phải QA ngôn ngữ toàn bộ.

## Bằng chứng đã đối chiếu

Đã mở segments_template.jsonl gốc, CP002_translations.jsonl, cp002_rules.txt và CP002_report.json cục bộ. CP002 gồm 2.565 bản dịch, 230 source khác nhau; 1.850 map, 72 gimmick, 615 Spirit hint, 28 story.

Quy tắc H trong CP002 áp theo source giống nhau cho family Spirit hint. Ví dụ "Use bombs well!" xuất hiện 4 lần trong từng resource fire, forest và thunder, tổng 12 đoạn đang có chung bản dịch "Tận dụng bom nhé!". "Flip the switches!" xuất hiện 27 lần trong từng resource ấy (81 đoạn), chung bản dịch. Đây không tự động là lỗi dịch: mục tiêu có thể giống nhau và gốc cũng giống nhau. Tuy nhiên không đủ bằng chứng rằng tất cả đã qua rà giọng riêng và ngữ cảnh phòng/cơ chế. Cần đối chiếu từng cụm, không thay đồng loạt bằng phiên bản khác chỉ để tạo khác biệt.

## Phạm vi QA còn mở

| Nhóm | Số đoạn CP002 | Trạng thái |
|---|---:|---|
| Spirit hint | 615 | Ưu tiên rà theo từng Spirit, message_id và phòng/cơ chế |
| Map | 1850 | Rà điều kiện, danh từ gameplay và chức năng trước khi xác nhận tái sử dụng |
| Gimmick | 72 | Rà như map; đặc biệt silver/gold/obsidian enemies và Metalize/Tablet |
| Story | 28 | Đối chiếu lại người nói/nghe, vai vế, câu liền trước/sau |
| CP001 | 205 | Rà lại các cụm thoại/UI đã dịch thử |

Các mục như "Beat silver enemies!" đang được hiểu là "Hạ địch chất liệu bạc!"; cách hiểu vật liệu cần kiểm chứng cơ chế, không khẳng định từ chuỗi đơn lẻ. Nếu thiếu bằng chứng, giữ trạng thái chờ ngữ cảnh. CP001 còn 11 đoạn deferred.

## Quy tắc nghiệm thu

Đọc nguồn liền cảnh; ghi nhận từng ID hoặc nhóm ID cùng chức năng đã kiểm tra. Phân biệt translation draft, context-reviewed, needs-context, runtime-tested. Chỉ ghi PASS ngữ nghĩa khi có đối chiếu thực tế; không dùng hash/token làm bằng chứng dịch đúng ngữ cảnh. Giữ glossary và ma trận xưng hô; không tự đổi tên Skill/Item. Không tăng tổng số đoạn dịch khi sửa bản dịch cũ.

Chưa thay bản dịch, chưa hoàn tất QA toàn bộ và chưa kiểm thử trong game tại mốc này.
