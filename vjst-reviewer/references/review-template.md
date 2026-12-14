# Mẫu báo cáo phản biện VJST

Mỗi bài xuất **2 file riêng**, lưu cùng thư mục với bản thảo (bài vòng 2 thì để trong thư mục của vòng đó):

| File | Người đọc | Ngôn ngữ | Tên file |
|---|---|---|---|
| Báo cáo chính thức | Tác giả (dán vào OJS) | Tiếng Anh | `<ID>-R<n>-Official-Report.md` |
| Báo cáo giải thích | Phản biện viên / biên tập viên | Tiếng Việt | `<ID>-R<n>-Giai-thich-VI.md` |

`R<n>` là vòng phản biện (R1, R2...).

---

## 1. Báo cáo chính thức (gửi tác giả)

### Quy tắc trình bày
- **Không** có tiêu đề, tiêu đề đoạn, chữ in đậm làm tiêu đề con, ghi chú ("Page numbers refer to...", "Values taken from chart data..."), Part A/B/C, hay mục Recommendation riêng.
- **Không** tách Major/Minor, không có mục Typos hay Questions riêng. Lỗi nhỏ gộp vào ý cuối, dạng gạch đầu dòng con.
- Độ dài khoảng 1 trang A4 (≈ 600–800 từ), không tính phiếu đánh giá.
- File mở đầu bằng **phiếu đánh giá OJS** (Khối 0), sau đó là một dòng `---`, rồi đến phần nhận xét gồm đúng 3 khối liên tiếp. Phiếu đánh giá dùng để tick vào các ô radio trên OJS; phần sau dòng `---` là văn bản dán vào ô nhận xét. Quy tắc "không tiêu đề, không ghi chú" áp dụng cho phần nhận xét.

**Khối 0: phiếu đánh giá OJS** (đúng 7 tiêu chí và 1 khuyến nghị, giữ nguyên tên tiêu chí bằng tiếng Anh như trên OJS; mỗi tiêu chí chọn một trong Good / Average / Poor)

| Tiêu chí | Good | Average | Poor |
|---|---|---|---|
| Originality | Bài toán, phương pháp hoặc kết quả mới rõ rệt so với công bố trước | Mở rộng nhỏ trên thiết lập đã biết | Phần lớn lặp lại công trình đã công bố |
| Importance in its field | Kết quả hữu ích cho nhiều người trong lĩnh vực | Có liên quan nhưng phạm vi hẹp | Ít giá trị cho lĩnh vực |
| Correctness | Phương pháp và kết quả đã kiểm, không thấy sai | Có lỗi nhỏ, không ảnh hưởng kết luận | Có sai sót hoặc mâu thuẫn ảnh hưởng kết luận chính |
| Technical quality | Thiết kế chặt chẽ, có kiểm chứng và đánh giá sai số | Đạt yêu cầu nhưng còn thiếu sót | Thiếu kiểm chứng hoặc thiếu phân tích then chốt |
| Clarity of presentation | Dễ theo dõi, đủ thông tin để lặp lại | Đọc được nhưng thiếu hoặc rối ở vài chỗ | Khó hiểu, thiếu nhiều thông tin |
| Adequacy of references | Cập nhật, đúng, đầy đủ | Có thiếu sót hoặc lỗi định dạng | Trùng lặp, thiếu, dẫn sai nguồn |
| Linguistic quality | Ít lỗi | Có lỗi nhưng không cản trở hiểu | Lỗi làm khó hiểu nội dung |

Referee's recommendation, chép nguyên văn một trong ba lựa chọn của OJS:
- Accept → *This paper could be accepted in its present form*
- Minor hoặc Major revisions → *This paper could be accepted on the following conditions*
- Reject → *This paper should be rejected for the following reasons*

Ràng buộc nhất quán:
- Correctness hoặc Technical quality = Poor thì không được chọn "accepted in its present form"; nếu lỗi ảnh hưởng kết luận chính và cần làm lại nghiên cứu thì chọn "rejected".
- "Accepted in its present form" chỉ khi không tiêu chí nào là Poor và không còn ý nghiêm trọng.
- Khuyến nghị ở Khối 0 phải khớp với câu dẫn ở Khối 2.
- Lý do chọn từng mức được giải thích trong báo cáo tiếng Việt (mục 3a), không ghi trong báo cáo chính thức.
- Trong file, mỗi tiêu chí là một dòng riêng và **cách nhau một dòng trống**; nếu không, khi xem Markdown các dòng sẽ dồn thành một đoạn.

Phần nhận xét gồm 3 khối:

**Khối 1: đoạn tóm tắt** (1 đoạn, tự diễn đạt, không chép abstract)
- Vòng 1: bài làm gì, bằng phương pháp nào, kết quả chính kèm số liệu, và 1 câu đánh giá chung.
- Vòng 2 trở đi: thêm phần bản sửa đã bổ sung gì. Nêu rõ ý nào của vòng trước **đã sửa đạt**, ý nào **sửa một phần**, ý nào **chưa sửa**, và tác giả có chạy thêm phân tích mới hay không.

**Khối 2: một câu dẫn nêu luôn quyết định.** Chọn một trong các câu sau:
- Accept: *The manuscript can be accepted after the following minor corrections:*
- Minor revisions: *The manuscript could be accepted after the following points are addressed:*
- Major revisions: *The manuscript could be considered for publication after the following major revisions:*
- Major revisions ở vòng cuối: *The manuscript could be considered for publication only after the following points are addressed. If points X–Y cannot be resolved, I would recommend rejection.*
- Reject: *The manuscript is rejected for the following main reasons:*, hoặc *I recommend rejection of the manuscript for the following main reasons:*
- Reject nhưng khuyến khích nộp lại: thêm câu *A resubmission that addresses them would deserve a new review.*

**Khối 3: các ý cần sửa, đánh số.**
- Xếp từ nặng đến nhẹ. Mỗi ý nêu: vị trí (Sec./Fig./Table/Eq./p.), vấn đề cụ thể kèm số liệu đã kiểm chứng, và việc tác giả cần làm.
- Ý có nhiều thành phần thì dùng gạch đầu dòng con.
- Ở vòng 2, nếu ý nào đã được yêu cầu từ vòng trước mà chưa sửa thì ghi rõ trong ý đó (ví dụ: "requested in Round 1 and still missing").
- Ý cuối gộp các lỗi nhỏ: tham chiếu, đơn vị, lỗi đánh máy, nhãn hình.

### Khung mẫu

```markdown
Originality: <Good | Average | Poor>

Importance in its field: <Good | Average | Poor>

Correctness: <Good | Average | Poor>

Technical quality: <Good | Average | Poor>

Clarity of presentation: <Good | Average | Poor>

Adequacy of references: <Good | Average | Poor>

Linguistic quality: <Good | Average | Poor>

Referee's recommendation: <một trong ba câu nguyên văn của OJS>

---

<Đoạn tóm tắt: động cơ, phương pháp, kết quả chính có số liệu. Ở vòng 2: đã sửa đạt / sửa một phần / chưa sửa.>

<Câu dẫn nêu quyết định>

1. <Vấn đề nặng nhất: vị trí, sai ở đâu, số liệu kiểm chứng, tác giả cần làm gì.>
2. <...>
   - <ý con nếu cần>
...
N. Several smaller points should also be corrected:
   - <lỗi nhỏ 1>
   - <lỗi nhỏ 2>
```

---

## 2. Báo cáo giải thích (tiếng Việt, cho phản biện viên)

Mục đích của file này là giải thích chi tiết từng ý trong báo cáo chính thức, để phản biện viên hiểu, tự kiểm lại và bảo vệ được từng nhận xét. File này **không gửi cho tác giả**, nên được dùng tiêu đề và bảng.

```markdown
# Bài <ID> – Vòng <n>: giải thích báo cáo phản biện

**Bài báo:** <tên bài> (<tác giả>)
**Tài liệu đã đối chiếu:** <bản thảo, file Word/PDF, dữ liệu biểu đồ nhúng, ảnh gốc, thư trả lời, báo cáo vòng trước, các bản review AI khác>
**Quyết định:** <Reject / Major / Minor / Accept>, kèm lý do 2–3 câu.

## 1. Bài báo làm gì
<2–4 câu bằng lời đơn giản: bài toán, phương pháp, kết quả chính, điểm đóng góp tác giả tuyên bố.>

## 2. Đối chiếu vòng trước (chỉ có từ vòng 2 trở đi)
| # | Yêu cầu vòng trước | Tác giả đã làm gì | Trạng thái (Đạt / Một phần / Chưa) | Bằng chứng trong bản sửa |

## 3a. Phiếu đánh giá OJS: lý do chọn mức
(Viết dạng danh sách, không dùng bảng. Mỗi lý do một dòng riêng, ghi ý tương ứng trong báo cáo chính thức.)

- **Originality: <mức>**
  - <lý do 1 (ý k)>
  - <lý do 2>
- **Importance in its field: <mức>**
  - <...>
- **Correctness: <mức>**
  - <...>
- **Technical quality: <mức>**
  - <...>
- **Clarity of presentation: <mức>**
  - <...>
- **Adequacy of references: <mức>**
  - <...>
- **Linguistic quality: <mức>**
  - <...>
- **Referee's recommendation: <câu nguyên văn của OJS>**
  - <vì sao chọn mức này>
  - <khớp với câu dẫn nào trong báo cáo chính thức>

## 3b. Giải thích từng ý (đánh số khớp với báo cáo chính thức)

### Ý 1. <tên ngắn của vấn đề>
- **Bài viết gì:** trích hoặc diễn giải ý của tác giả, ghi vị trí.
- **Vấn đề:** sai hoặc thiếu ở đâu, giải thích cơ sở khoa học. Có công thức thì viết bằng LaTeX.
- **Cách kiểm chứng:** nguồn số liệu (văn bản, bảng, dữ liệu chart nhúng, ảnh gốc, tự tính lại) và phép tính từng bước.
- **Vì sao quan trọng:** ảnh hưởng đến luận điểm hay kết luận nào của bài.
- **Tác giả cần làm:** việc cụ thể, và thế nào là sửa đạt.
- **Mức chắc chắn:** Chắc chắn / Khả năng cao / Cần tác giả xác nhận, kèm lý do.

(lặp lại cho mọi ý, kể cả ý gộp lỗi nhỏ)

## 4. Những điểm đã loại khỏi báo cáo chính thức
| Điểm | Nguồn đề xuất (Gemini / Claude / ARS) | Lý do loại (sai khi kiểm lại, không kiểm chứng được, ngoài phạm vi, do lỗi chuyển đổi file) |

## 5. Gợi ý khi nhận bản sửa vòng sau
<3–5 dấu hiệu cụ thể để biết tác giả đã sửa đạt hay chưa.>
```
