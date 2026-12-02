# Avalon Code (USA) — Votri Valley | Quy chuẩn Việt hóa v1.1 (CP002-QA)

## Phạm vi
- ROM YOGE revision 0; SHA-256 c45e5df17c006268506af0371d0c811048e118220e9297967a1e283c6c65deb9.
- Đọc tài liệu bàn giao gốc, docs/CHARACTERS.md, docs/GLOSSARY.md và CHECKPOINT.md trước mỗi batch.
- Chỉ làm nhánh avalon-code; không merge main hay đụng dự án khác.
- Nguồn dịch: analysis/segments_template.jsonl trong ZIP gốc; giữ bản nguồn sạch. Chỉ sửa translation_vi và status theo quy ước được xác nhận; giữ resource, record_index, message_id, segment_index, source, thứ tự. Khóa ghép đủ 4 trường, không dùng message_id đơn lẻ.
- Đợt CP000 là thiết lập ngôn ngữ, không phải bản dịch hoàn thiện. Không có ROM trong ZIP; chưa có importer, font Việt, rebuild hay test game. Pilot kỹ thuật phải qua trước khi dịch đại trà theo PROMPT_CLOUD.md.

## Ưu tiên chất lượng theo yêu cầu người dùng (CP002-QA, 02/12/2026)

- "Dịch nhiều hơn" nghĩa là dành công sức đọc và dịch nhiều cảnh trong một phiên, KHÔNG có nghĩa tăng số ID bằng nhân bản bản dịch. Không áp KPI cứng 1.000–3.000 đoạn/phiên. Nếu cảnh khó, chấp nhận ít hơn và báo đúng tiến độ.
- Với hội thoại và gợi ý có giọng nhân vật: đọc nguyên cụm record, nhãn người nói, người nghe, các đoạn trước/sau và biến thể. Đối chiếu CHARACTERS.md; nếu chưa đủ chứng cứ thì đánh dấu cần ngữ cảnh, không tự gán giới tính hoặc vai vế. Cấm tự áp bản dịch cho tất cả chuỗi EN trùng nhau giữa cảnh, nhân vật hoặc resource. Bản dịch giống nhau có thể hợp lý sau khi đã đối chiếu từng trường hợp; không ép mỗi Spirit nói khác khi nguồn thực sự cố ý giống nhau.
- Chỉ tái sử dụng UI/nhiệm vụ mang tính hệ thống khi đối chiếu được chức năng, message_id/record, source, loại điều kiện, đối tượng, kết quả và biến thể. Không dùng cùng message_id hoặc cùng chuỗi EN như chứng cứ duy nhất. Tạo phạm vi và danh sách ID đã rà; trường hợp mơ hồ phải tách ra.
- Từng cụm dịch phải rà lại với nguồn về đủ ý, phủ định, điều kiện, tính nhất quán, ngôi xưng, sắc thái, thuật ngữ. Gen Z vừa phải theo nhân vật, không thêm ý, không đùa trong cảnh nghiêm túc. Giữ tên Skill/Item/Code/tên riêng tiếng Anh.
- Phân biệt thống kê: số đoạn có bản dịch nháp; số chuỗi khác nhau; số đoạn đã rà ngữ cảnh; số giữ EN; số chờ ngữ cảnh. PASS token/ID không đồng nghĩa PASS ngôn ngữ. Chỉ đánh dấu đã rà ngữ cảnh sau khi thực sự đối chiếu; không công bố tỷ lệ hoàn thành đã duyệt khi chỉ có nháp.
- Trước khi mở rộng dịch bằng mẫu mới, ưu tiên review CP002 theo docs/CP002_CONTEXT_QA.md. Giữ file bản dịch cũ để đối chiếu, sửa bằng overlay có ghi ID/lý do, không ghi đè nguồn hay tính bản sửa thành lượt dịch mới.

## Giọng văn
- Gen Z vừa phải, trẻ, dí dỏm, nhanh gọn; vẫn là fantasy RPG. Ưu tiên cách nói tự nhiên: "Ủa?", "Căng vậy?", "Khoan đã!", "Rồi xong!", "Có gì đâu mà rén." chỉ khi sắc thái gốc phù hợp.
- Rempo được cà khịa mạnh nhất; Mieli lí lắc; Neaki lạnh và khô; Ur điềm đạm. Không cho vua, tướng, người lớn tuổi hay phản diện nói y như Rempo.
- Cảnh tình cảm mềm, chân thành; bi kịch, chiến tranh, mất mát, bệnh tật, hy sinh và lời thề giữ cảm xúc, không meme hóa. Không thêm tình tiết, lời tục, đại từ miệt thị hoặc tình cảm ngoài nguồn.
- Tên người chơi dùng đúng ^character1^, không tự điền tên hay giới tính. Tránh anh/em theo giới tính khi kịch bản dùng chung hai lựa chọn nhân vật; dùng tớ/cậu hoặc tôi/cậu, tên và lược đại từ phù hợp. Chỉ đổi theo quan hệ và tuyến đã xác định.
- Tên riêng, item, monster/boss, địa danh, School, danh hiệu công thức, tên skill, Code và thuật ngữ cơ chế giữ đúng tiếng Anh USA; không dịch Book of Prophecy thành tên khác. Động từ, mô tả, hội thoại, UI thông thường dịch tiếng Việt. Nhãn người nói trong 【】 giữ nguyên giai đoạn đầu.
- Chọn theo ngữ cảnh: "fire" nói về lửa thì dịch; Fire Code, FIRE, Fire Spirit là thuật ngữ giữ nguyên. Tương tự "sword" nói về thanh kiếm chung có thể dịch, Sword tên item/loại khắc chế thì giữ.
- Ví dụ giọng (minh họa, chưa nhập game): Rempo "Not so fast!" → "Khoan! Đâu có dễ vậy!"; Neaki "..." giữ "..."; Ur nói rõ, trang nhã; Fana không đùa khi nói về bệnh tật. Không dùng cùng một bản dịch máy móc cho mọi lời chào.
- Với trang sách, giữ văn phong mô tả gọn, đủ số liệu, điều kiện, tác dụng. UI ngắn, thống nhất. Khi chưa rõ bề rộng font, giữ xuống dòng và cấu trúc nguồn; không bỏ dấu để ép vừa.

## Mã và kiểm định
- Giữ nguyên từng ^character1^, ^SCC00^, ^SCC01^, %SCC0% đến %SCC3%, mã Code, số liệu, LF/CR, U+3000, dấu 【】, ●, ■, ・, ★, ☆, × và ký hiệu điều khiển khác khi chưa xác định. Không tự dịch mã, không biến source_view <U+XXXX> thành text.
- Giữ số lượng đoạn và thứ tự; không gộp nhiều record thành một. Các record có nhiều đoạn/biến thể được dịch cùng ngữ cảnh. Chuẩn tiếng Việt NFC, lưu UTF-8 JSONL; raw payload khi rebuild là trách nhiệm công cụ kỹ thuật.
- Nhãn 【...】 là đầu mối người nói, không khẳng định engine dùng quy tắc liên kết duy nhất. Đọc record lân cận, biến thể, tên file và tình tiết; đối chiếu chéo khi đổi xưng hô.
- Chuỗi lặp chỉ tái sử dụng nếu cùng nghĩa, người nói/nghe và tình huống. Các đoạn trống, debug, tiếng Nhật còn sót giữ cấu trúc, phân loại riêng, không tính bừa là đã dịch.
- Mỗi batch lưu ID/nguồn/bản dịch, trạng thái, các câu thiếu ngữ cảnh, thay đổi glossary, kết quả validator và checkpoint. QA token theo thứ tự, khóa duy nhất, metadata, Unicode NFC; QA ngôn ngữ độc lập với QA runtime. Chỉ đánh dấu bản chơi được sau kiểm tra font/emulator.
