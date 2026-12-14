---
name: vjst-reviewer
description: >-
  Đọc bản thảo học thuật (PDF/DOCX) bằng Vision, trích xuất văn bản, biểu đồ, bảng, công thức
  thành PaperDossier, kiểm chứng từng số liệu, đánh giá qua academic-research-suite, rồi xuất
  2 file: báo cáo phản biện chính thức tiếng Anh gửi tác giả (tóm tắt, câu dẫn nêu quyết định,
  các ý đánh số, khoảng 1 trang A4) và báo cáo tiếng Việt giải thích chi tiết từng ý. Dùng cho
  phản biện vòng 1, vòng 2 (re-review) và tổng hợp nhiều bản review (Gemini, Claude, ARS) thành
  một bản chính thức.
---

# VJST Reviewer

## Overview
Kỹ năng này tự động hóa quy trình đọc và phản biện bản thảo VJST. Agent đọc trực tiếp file PDF hoặc DOCX, trích xuất dữ liệu đa phương thức, kiểm chứng chéo luận điểm với hình, bảng và dữ liệu gốc, rồi lập PaperDossier. Sau đó gọi `academic-research-suite` để đánh giá, và xuất **2 báo cáo**: một bản chính thức gửi tác giả, một bản giải thích tiếng Việt cho phản biện viên.

## Dependencies
- `academic-research-suite`: bắt buộc dùng để đánh giá bản thảo sau khi trích xuất dữ liệu.
- `humanizer`: tinh chỉnh văn phong, loại bỏ mẫu câu rập khuôn của AI.
- `references/leek-review-guidelines.md`: nguyên tắc viết phản biện. **Bắt buộc đọc** trước bước 4.
- `references/review-template.md`: khung của 2 báo cáo đầu ra. **Bắt buộc dùng** ở bước 6.

## Quick Start
- "Dùng vjst-reviewer để xử lý bài này." → chạy đủ các bước 1–6.
- "Tổng hợp nhận xét của Gemini và Claude thành bản chính thức" → bỏ qua bước 4, làm bước 2 (kiểm chứng) trên các bản review sẵn có, rồi làm bước 5–6.
- Bài vòng 2 trở đi → làm thêm bước 3b.

## Workflow

### 1. Phân tích đa phương thức
- Đọc file PDF/DOCX hoặc ảnh bài báo. Với DOCX, ưu tiên đọc **dữ liệu biểu đồ nhúng** (`word/charts/chart*.xml`) và **ảnh gốc** (`word/media/`), vì chúng chính xác hơn bản PDF chuyển đổi.
- Ghi nhận: Abstract, luận điểm (claims), kết luận; dữ liệu và xu hướng trên hình; bảng số liệu (dựng lại); công thức (chuyển sang LaTeX).

### 2. Xác minh chéo (bắt buộc với mọi số liệu đưa vào báo cáo)
- Đối chiếu từng claim với hình, bảng và dữ liệu gốc. Tự tính lại các phép tính then chốt (cân bằng lực, công suất, tỉ lệ phần trăm, quy tắc đòn bẩy...) bằng script khi cần.
- Lập bản đồ bằng chứng (Evidence Map) và danh sách khối thông tin không chắc chắn (Uncertain Blocks).
- **Không bịa số liệu.** Một con số chỉ được đưa vào báo cáo khi đã kiểm trong bản thảo, trong dữ liệu gốc, hoặc bằng phép tính có ghi lại. Con số lấy từ nguồn ngoài mà bài không có thì loại, hoặc ghi rõ là cần tác giả xác nhận.
- Khi tổng hợp nhiều bản review (Gemini, Claude, ARS): mỗi ý phải được kiểm lại trên nguồn gốc. Nếu các bản mâu thuẫn nhau thì nguồn gốc quyết định. Loại các ý sai, ý không kiểm chứng được, và lỗi chỉ do chuyển đổi file (chú thích hình bị cắt hoặc mất ký tự khi chuyển DOCX sang PDF). Ghi các ý đã loại vào mục 4 của báo cáo giải thích.

### 3. Lập hồ sơ (PaperDossier)
- Đóng gói thành `PaperDossier` gồm: Title, Summary, Claims, Evidence Map, Uncertain Blocks, Key Contributions, Equations.

### 3b. Đối chiếu vòng trước (chỉ từ vòng 2 trở đi)
- Đọc báo cáo vòng trước, thư trả lời của tác giả và bản sửa.
- Với từng yêu cầu cũ, xác định trạng thái **Đạt / Một phần / Chưa**, và tìm bằng chứng **trong bản thảo**. Câu trả lời chỉ có trong thư mà không có trong bài thì không tính là đã sửa.
- Kiểm tra xem tác giả có chạy thêm phân tích mới không, hay chỉ diễn giải lại.
- Kiểm tra phần mới bổ sung có mâu thuẫn với kết quả cũ hay không. Lỗi mới phát sinh trong bản sửa thường là vấn đề nặng nhất.

### 4. Đánh giá bản thảo (ARS handoff)
- Gọi `academic-research-suite` (`/ars-reviewer` hoặc `ars/academic-paper-reviewer/WORKFLOW.md`), với `PaperDossier` làm đầu vào.
- Chỉ giữ các ý thuộc 4 loại nghiêm trọng của Leek: luận điểm không được chứng minh; phương pháp hoặc kết quả sai; thiếu thông tin then chốt; không đọc hiểu được. Thiếu dữ liệu hoặc mã nguồn công khai cũng là ý nghiêm trọng. Các ý khác là lỗi nhỏ.
- Chọn quyết định theo quy tắc vàng: không đề nghị sửa nếu bài vẫn không đủ giá trị khi tác giả sửa hết, khi đó chọn Reject.
- Ở vòng 2: Major mà tác giả không làm các yêu cầu cốt lõi, hoặc phần bổ sung làm lộ sai sót cơ bản, thì chọn Reject. Nếu lỗi còn khả năng chỉ do trình bày hoặc thiết lập, chọn Major vòng cuối và nêu rõ điều kiện reject.

### 5. Tinh chỉnh văn phong
- Chuyển cả 2 báo cáo qua `humanizer`. Loại câu sáo rỗng như "comprehensive", "remarkable", "valuable insights", "clearly demonstrates" và lời khen chung chung. Mỗi câu phải chứa thông tin kiểm chứng được.

### 6. Xuất 2 báo cáo
Theo đúng `references/review-template.md`. Lưu file `.md` cạnh bản thảo, không chỉ in ra chat.

**(a) Báo cáo chính thức gửi tác giả**: `<ID>-R<n>-Official-Report.md`, tiếng Anh, khoảng 1 trang A4.
- Mở đầu bằng **phiếu đánh giá OJS**: 7 tiêu chí (Originality, Importance in its field, Correctness, Technical quality, Clarity of presentation, Adequacy of references, Linguistic quality), mỗi tiêu chí Good / Average / Poor theo thang trong template, và **Referee's recommendation** chép nguyên văn một trong ba lựa chọn của OJS. Mỗi tiêu chí một dòng, cách nhau một dòng trống. Khuyến nghị phải khớp với câu dẫn quyết định. Sau phiếu là một dòng `---`.
- Phần nhận xét sau dòng `---` gồm 3 khối liên tiếp: **đoạn tóm tắt** → **câu dẫn nêu quyết định** → **các ý đánh số**.
- Không tiêu đề, không tiêu đề đoạn, không ghi chú, không Part A/B/C, không tách Major/Minor, không mục Typos hay Questions riêng.
- Xếp ý từ nặng đến nhẹ. Lỗi nhỏ gộp vào ý cuối dạng gạch đầu dòng con.
- Vòng 2: đoạn tóm tắt nêu rõ ý nào đã sửa đạt, sửa một phần, chưa sửa.

**(b) Báo cáo giải thích tiếng Việt**: `<ID>-R<n>-Giai-thich-VI.md`.
- Có mục 3a giải thích lý do chọn mức cho từng tiêu chí của phiếu đánh giá OJS, viết dạng danh sách (mỗi lý do một dòng), dẫn tới ý tương ứng.
- Giải thích chi tiết **từng ý** của báo cáo chính thức, đánh số khớp nhau. Mỗi ý gồm: bài viết gì, vấn đề, cách kiểm chứng (nguồn và phép tính), vì sao quan trọng, tác giả cần làm gì, mức chắc chắn.
- Có bảng đối chiếu vòng trước (từ vòng 2), danh sách các ý đã loại kèm lý do, và gợi ý kiểm tra bản sửa vòng sau.
- Công thức viết bằng LaTeX.

## Common Mistakes
- **Ảo giác số liệu:** bịa số đọc từ hình mờ, hoặc mượn số từ nguồn ngoài không có trong bài. Phải kiểm chứng, hoặc ghi vào Uncertain Blocks.
- **Tin bản review khác mà không kiểm:** chép ý của Gemini, Claude hay ARS mà không đối chiếu nguồn gốc. Ví dụ đã gặp: đọc sai nhãn "Min = 25" thành 20; coi trục hiển thị đến 40 s là dữ liệu dừng ở 40 s; coi lỗi chuyển đổi PDF là lỗi của tác giả.
- **Sai định dạng báo cáo chính thức:** còn tiêu đề, ghi chú, Part A/B/C, tách Major/Minor, hoặc thiếu câu dẫn nêu quyết định.
- **Phiếu đánh giá lệch với nhận xét:** thiếu phiếu OJS, chấm Correctness hoặc Technical quality "Good" trong khi báo cáo nêu lỗi làm sai kết luận, hoặc khuyến nghị trên phiếu khác với câu dẫn quyết định.
- **Ý mơ hồ:** nêu lỗi chung chung ("phương pháp chưa thuyết phục") mà không chỉ vị trí, số liệu và cách sửa.
- **Vòng 2 hời hợt:** không nói rõ cái gì đã đạt, cái gì chưa; tính câu trả lời trong thư là đã sửa dù bản thảo không đổi.
- **Bỏ quên công thức:** không chuyển công thức sang LaTeX trong Dossier và báo cáo giải thích.
- **Dừng nửa chừng:** chỉ xuất Dossier, hoặc chỉ xuất một trong hai báo cáo.
