# Nguyên tắc viết phản biện (theo Leek group)

Nguồn: https://github.com/jtleek/reviews (Jeff Leek, GPL-2.0). Bản gốc tiếng Anh lưu tại
`G:\My Drive\VJST\reviews\README.md`. File này là bản tóm tắt áp dụng cho VJST.

## Nhiệm vụ của phản biện viên
Một bài báo gồm 4 phần: phương pháp, dữ liệu, kết quả, luận điểm (claims). Phản biện viên cần:
1. Đánh giá phương pháp, dữ liệu, kết quả có đúng và được mô tả đủ rõ không.
2. Đánh giá luận điểm có được dữ liệu/kết quả chứng minh không.
3. Đánh giá mức độ quan trọng của luận điểm và sự phù hợp với tạp chí.

Mặc định coi tác giả là người làm khoa học nghiêm túc. Mọi nhận xét phải "show your work":
chỉ rõ hình, bảng, đoạn, trang, dòng; dẫn tài liệu khi có thể.

## Áp dụng cho VJST (ưu tiên hơn cấu trúc A/B/C bên dưới)
Báo cáo chính thức gửi tác giả không tách thành 3 phần. Nó gồm: đoạn tóm tắt → một câu dẫn
nêu luôn quyết định (ví dụ "The manuscript is rejected for the following main reasons:") → các ý
cần sửa đánh số, xếp từ nặng đến nhẹ, không tách Major/Minor. Khung chi tiết nằm trong
`review-template.md`. Nội dung bên dưới vẫn dùng để lọc ý, chọn quyết định và giữ giọng văn.

## Cấu trúc báo cáo: 3 phần (nguyên bản Leek)

### A. Comments to the authors
- **Summary**: 1 đoạn, tự diễn đạt (động cơ, phương pháp, kết quả). KHÔNG chép lại abstract.
- **Major issues** (gạch đầu dòng). Chỉ được là một trong 4 loại:
  1. Luận điểm không được dữ liệu chứng minh.
  2. Phương pháp hoặc kết quả có vẻ sai hoàn toàn.
  3. Thiếu thông tin then chốt.
  4. Bài không thể đọc hiểu dù đã cố gắng.
  Không công bố dữ liệu/mã nguồn kèm link và hướng dẫn cụ thể cũng là major issue.
  Mỗi ý phải cụ thể (hình/đoạn/kết quả nào) và nêu cách tác giả có thể khắc phục.
- **Minor issues** (gạch đầu dòng): mô phỏng thiếu trường hợp, hình thiếu nhãn trục,
  kết quả thừa không liên quan đến luận điểm...
- **Typos**: không bắt buộc. Nếu có, ghi dạng "Trang x, dòng z: sửa ... thành ...".
  Quá nhiều lỗi chính tả → minor issue; không đọc được → major issue.

Phần gửi tác giả KHÔNG được chứa:
- Khuyến nghị chấp nhận/từ chối. (Riêng ở VJST, quyết định được nêu một lần trong câu dẫn vào danh sách các ý; không nhắc lại ở chỗ khác.)
- Yêu cầu trích dẫn bài của chính phản biện viên.
- Yêu cầu thí nghiệm/mô phỏng không cần thiết để chứng minh luận điểm chính.
- Lời lẽ xúc phạm hoặc mỉa mai.

### B. Comments to the editor
Có thể để trống. Nếu viết thì tối đa 1 đoạn, không chứa phê bình mới chưa có trong phần gửi
tác giả; có thể nêu mức độ thú vị và sự phù hợp với độc giả tạp chí. Phải nhất quán với phần A.

### C. Recommendation
- **Reject**: phương pháp/kết quả/luận điểm sai rõ ràng; lỗi lớn không thể sửa; hoặc không
  cải thiện so với hiện trạng.
- **Major revisions**: vấn đề nghiêm trọng nhưng sửa được, và nếu tác giả sửa hết thì sẵn sàng chấp nhận.
- **Minor revisions**: chỉ còn vấn đề nhỏ, chắc chắn sửa được, sửa xong thì chấp nhận.
- **Accept**: hiếm; khi chỉ còn các góp ý mang tính lựa chọn.

Quy tắc vàng: KHÔNG chọn Major/Minor revisions nếu bài không đủ hay để chấp nhận ngay cả khi
tác giả làm hết yêu cầu — khi đó chọn Reject và giải thích.

## Độ dài và giọng văn
- Báo cáo tốt thường 1–2 trang, gạch đầu dòng.
- Ngắn gọn, chính xác, mang tính xây dựng, lịch sự.
- Không viết lại bài, không ép tác giả theo quan điểm riêng, không bới lông tìm vết.

## Phản biện vòng 2 (re-review)
- Đã đề nghị Minor, tác giả sửa xong → Accept.
- Đã đề nghị Major, tác giả sửa hết major/minor → Accept.
- Đã đề nghị Major, tác giả không làm → Major revisions với các vấn đề còn tồn đọng.
- Bản sửa cho thấy phương pháp sai/không thú vị → Reject.
