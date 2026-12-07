---
name: van-ban-dang
description: "Soạn và trình bày văn bản của Đảng (chi bộ, đảng uỷ, cấp uỷ, cơ quan đảng) ra file .docx đúng thể thức theo Hướng dẫn 05-HD/VPTW ngày 27/5/2026 (thay Hướng dẫn 36-HD/VPTW); có chế độ văn bản hành chính theo Nghị định 30/2020/NĐ-CP. Dùng khi người dùng gọi /van-ban-dang, hoặc cần soạn/chuẩn hoá công văn, báo cáo, nghị quyết, tờ trình, kế hoạch, thông báo của chi bộ/đảng uỷ hay của cơ quan, đơn vị sự nghiệp; kiểm tra thể thức văn bản Đảng hoặc văn bản hành chính."
---

# Văn bản Đảng (và văn bản hành chính NĐ 30)

Alias gọi nhanh: `/van-ban-dang`.

## 1. Chọn chế độ thể thức (bước bắt buộc, làm trước khi soạn)

| Ai ban hành / ai ký | Chế độ | Căn cứ |
| --- | --- | --- |
| Chi bộ, đảng uỷ, ban thường vụ, cấp uỷ, uỷ ban kiểm tra, cơ quan tham mưu của Đảng, đại hội đảng | `dang` | Hướng dẫn 05-HD/VPTW ngày 27/5/2026 của Văn phòng Trung ương Đảng (thực hiện Quy định 399-QĐ/TW ngày 09/01/2026) |
| **Viện Hàn lâm KH&CN Việt Nam (VHL) và mọi đơn vị trực thuộc VHL** (NXB KHTN&CN, các viện, tạp chí…), kể cả khi người ký là thủ trưởng (Giám đốc, Viện trưởng) | `dang` | VHL là đơn vị sự nghiệp của Đảng (05-HD/VPTW ghi ký hiệu riêng VHLKHCNVN) |
| Cơ quan nhà nước, đơn vị sự nghiệp **không** thuộc khối Đảng (bộ, sở, UBND, trường đại học công lập…) | `nd30` | Phụ lục I Nghị định 30/2020/NĐ-CP |

- Hướng dẫn 36-HD/VPTW (2018) đã hết hiệu lực; không dùng nữa.
- Văn bản Đảng dùng chung khổ A4, phông Times New Roman, lề trái 30 mm và lề phải 15 mm như NĐ 30, nhưng **tiêu đề, cỡ chữ, cách ghi số ký hiệu, đề ký và nơi nhận khác NĐ 30**. Không trộn hai thể thức trong một văn bản.
- Người dùng nói "theo NĐ 30" cho một văn bản của chi bộ/đảng uỷ: nhắc ngắn rằng văn bản Đảng theo 05-HD/VPTW, phần kỹ thuật chung (khổ giấy, lề, phông) vẫn tương thích NĐ 30; nếu người dùng vẫn muốn NĐ 30 thì làm theo người dùng.
- Không chắc ai ký thì hỏi một câu trước khi dựng file.

### Quy tắc riêng cho VHL và đơn vị trực thuộc (bắt buộc)
- Mọi văn bản của NXB và các đơn vị thuộc VHL trình bày theo thể thức Đảng: tiêu đề "ĐẢNG CỘNG SẢN VIỆT NAM", có dấu sao (*), số ký hiệu dạng `Số 15-BC/NXB` (không có dấu hai chấm).
- Quy tắc nội bộ của VHL: tên cơ quan cấp trên ở trang đầu luôn ngắt dòng sau chữ "VIỆN HÀN LÂM":
  ```
  VIỆN HÀN LÂM
  KHOA HỌC VÀ CÔNG NGHỆ VN
  NHÀ XUẤT BẢN KHOA HỌC TỰ NHIÊN VÀ CÔNG NGHỆ   ← tên đơn vị ban hành (in đậm)
  *
  Số ...-BC/NXB
  ```
  Viết tắt "VN", không viết "VIỆT NAM" ở dòng này (quy tắc nội bộ VHL). **Ngoại lệ:** khi tên có chữ "ĐẢNG BỘ" (hoặc "ĐẢNG UỶ") đứng trước, tức văn bản của chi bộ/đảng uỷ, thì **không viết tắt**: "ĐẢNG BỘ VIỆN HÀN LÂM" / "KHOA HỌC VÀ CÔNG NGHỆ VIỆT NAM". Không ngắt thành "VIỆN HÀN LÂM KHOA HỌC / VÀ CÔNG NGHỆ VIỆT NAM". Tên đơn vị ban hành quá dài thì ngắt ở chỗ hợp nghĩa, ví dụ "NHÀ XUẤT BẢN KHOA HỌC / TỰ NHIÊN VÀ CÔNG NGHỆ".
- Văn bản của chi bộ trong VHL (ví dụ báo cáo của Chi bộ NXB gửi Đảng uỷ Viện Hàn lâm):
  ```
  ĐẢNG BỘ VIỆN HÀN LÂM                     ĐẢNG CỘNG SẢN VIỆT NAM
  KHOA HỌC VÀ CÔNG NGHỆ VIỆT NAM
  CHI BỘ NHÀ XUẤT BẢN KHOA HỌC   (đậm)
  TỰ NHIÊN VÀ CÔNG NGHỆ          (đậm)
               *
         Số    -BC/CB
  ```
  Ký hiệu dùng "/CB"; đề ký `T/M CHI BỘ` / `BÍ THƯ` / họ tên; Nơi nhận ghi "- Đảng uỷ Viện Hàn lâm (để báo cáo);" … "- Lưu Chi bộ.". Không có "Kính gửi". Mẫu: `assets/meta-chibo-nxb.json`.
- Phân biệt: văn bản chính quyền của NXB (Giám đốc ký) dùng "VIỆN HÀN LÂM / … / NHÀ XUẤT BẢN …", ký hiệu "/NXB"; văn bản của Chi bộ NXB (Bí thư ký) dùng "ĐẢNG BỘ VIỆN HÀN LÂM / … / CHI BỘ …", ký hiệu "/CB". Hỏi rõ trước khi soạn nếu chưa biết là văn bản nào.
- Thủ trưởng đơn vị ký trực tiếp: `GIÁM ĐỐC` / Họ tên. Cấp phó ký thay: `K/T GIÁM ĐỐC` / `PHÓ GIÁM ĐỐC` / Họ tên. Trong chế độ `dang`, chức vụ người ký không in đậm.
- Mẫu meta: `assets/meta-nxb-vhl.json`.

Thông số chi tiết: `references/hd05-vptw-2026.md` (Đảng) và `references/nd30-2020.md` (hành chính). Đọc file tương ứng trước khi trình bày.

## 2. Quy trình

1. Xác định: chế độ, tên loại văn bản (công văn, báo cáo, nghị quyết, tờ trình, kế hoạch, thông báo, quyết định…), cơ quan cấp trên trực tiếp, cơ quan ban hành, số/ký hiệu, địa danh, ngày, trích yếu, nơi nhận, quyền hạn đề ký, chức vụ, họ tên người ký. Thiếu thông tin thì để trống có đánh dấu, không bịa (số văn bản để `...`).
2. Soạn nội dung bằng Markdown (tiêu đề `#`, `##`… cho phần/mục; bảng Markdown cho bảng biểu). Văn phong hành chính, ngắn gọn; viện dẫn văn bản ghi đủ tên loại, số ký hiệu, ngày, cơ quan ban hành, trích yếu ở lần đầu.
3. Viết file meta JSON. Mẫu: `assets/meta-nxb-vhl.json` (đơn vị thuộc VHL), `assets/meta-dang.json` (chi bộ), `assets/meta-nd30.json` (hành chính ngoài khối Đảng).
4. Dựng file:
   ```bash
   python3 ~/.claude/skills/van-ban-dang/scripts/build_docx.py noi_dung.md meta.json "Ten van ban.docx"
   ```
   Script cần `pandoc` và `python-docx`. Bảng biểu dài có thể đặt sang trang ngang bằng dòng riêng `@@LANDSCAPE@@` trong Markdown (từ đó đến hết văn bản là trang ngang).
5. **Double check (bắt buộc, xem mục 5).** Chưa chạy script kiểm tra, chưa lưu PDF và chưa xem đủ mọi trang bằng vision thì không báo là xong.
6. Báo người dùng đường dẫn file, kết quả double check và các ô còn trống.

## 3. Những điểm hay sai

**Văn bản Đảng (05-HD/VPTW):**
- Tiêu đề "ĐẢNG CỘNG SẢN VIỆT NAM" ở góc phải, in hoa cỡ 15 đứng đậm, có đường kẻ ngang nét liền dài bằng tiêu đề.
- Góc trái là tên cơ quan cấp trên trực tiếp (in hoa 14 đứng) và tên cơ quan ban hành (in hoa 14 đứng đậm). Bên dưới là dấu sao (*).
- Số ký hiệu ghi **không có dấu hai chấm**: `Số 15-BC/CB`, `Số 03-CV/ĐU`. Số dưới 10 thêm số 0, giữa số và ký hiệu là gạch nối, giữa tên loại và cơ quan là gạch chéo.
- Ký hiệu cơ quan: chi bộ `CB`, đảng uỷ `ĐU`, uỷ ban kiểm tra `UBKT`, Viện Hàn lâm KH&CN VN `VHLKHCNVN`.
- Công văn không có tên loại. Trích yếu "về việc …" in thường cỡ 12 nghiêng, đặt dưới số ký hiệu.
- Tên loại văn bản in hoa cỡ 16 đậm. Trích yếu in thường cỡ 14 đậm. Bên dưới là `-----` (05 gạch nối).
- Nội dung cỡ 14, dàn đều hai lề, lùi đầu dòng 10 mm, cách đoạn ≥ 6pt, giãn dòng Exactly 18–22pt, kết thúc bằng dấu chấm.
- Đề ký: `T/M CHI BỘ` / `T/M BAN THƯỜNG VỤ` / `T/M ĐẢNG UỶ` (in hoa 14 **đậm**). Chức vụ `BÍ THƯ` hoặc `PHÓ BÍ THƯ` (in hoa 14 **không đậm**). Họ tên in thường 14 đậm, không ghi học hàm, học vị. Ký thay dùng `K/T`, thừa lệnh dùng `T/L`.
- "Nơi nhận:" in thường 14 đứng, **gạch chân**. Danh sách cỡ 12, mỗi dòng kết thúc bằng `;`, dòng lưu kết thúc bằng `.`. Với công văn, dòng đầu là "- Như trên;".
- "Kính gửi:" in thường 14 nghiêng, không đậm; tên nơi nhận 14 đứng, mỗi nơi một dòng bắt đầu "- ", kết thúc ";".
- "Kính gửi" bắt buộc với công văn (mục 9.2.3 HD 05); tờ trình dùng "Kính trình" (9.2.4). Báo cáo gửi trực tiếp cấp trên (ví dụ NXB báo cáo Viện Hàn lâm) cũng ghi "Kính gửi" khi người dùng yêu cầu: khai báo ở trường `kinh_gui` của meta (không gõ tay vào nội dung), script đặt giữa trang dưới trích yếu, "Kính gửi:" nghiêng, tên nơi nhận đứng. Khi có "Kính gửi" thì dòng đầu "Nơi nhận" là "- Như trên;", không lặp lại cơ quan đã ghi ở "Kính gửi". Không chắc thì hỏi người dùng.
- Khối "Nơi nhận" + chữ ký không được nằm một mình trên trang: script giữ 2 đoạn nội dung cuối cùng trang với khối chữ ký (keep_with_next, cantSplit); khi soát ảnh phải kiểm tra trang chữ ký.
- Ô số liệu chưa có ghi "[...]" (hoặc "[...%]"); script tự tô đỏ để dễ tìm và điền (tắt bằng "no_red_placeholders": true trong meta). Điền xong thì bỏ màu đỏ trước khi trình ký.
- Khối "Nơi nhận" + chữ ký không được nằm một mình trên trang: script giữ 2 đoạn nội dung cuối cùng trang với khối chữ ký (keep_with_next, cantSplit); khi soát ảnh phải kiểm tra trang chữ ký.
- Số trang ở giữa, cách mép trên 10 mm, cỡ 14, không hiện ở trang 1.
- Viết "uỷ" (dấu trên chữ y) theo cách viết của 05-HD/VPTW: Đảng uỷ, cấp uỷ.

**Văn bản hành chính (NĐ 30):** xem `references/nd30-2020.md`. Khác biệt chính so với văn bản Đảng:
- Số ký hiệu có dấu hai chấm: `Số: 15/BC-NXB`.
- Quốc hiệu cỡ 12–13, tiêu ngữ cỡ 13–14.
- Tên loại cỡ 13–14.
- Đề ký dùng `TM.`, `KT.`, `TL.`, `TUQ.`; chức vụ in đậm.
- "Nơi nhận:" cỡ 12 nghiêng đậm; danh sách cỡ 11.

### Tên viết tắt của NXB
- Nhà xuất bản Khoa học tự nhiên và Công nghệ viết tắt là **NXB**: lần đầu ghi đủ tên kèm "(sau đây gọi tắt là NXB)", các phần sau chỉ ghi "NXB" (hoặc "Nhà xuất bản"), không ghi "NXB KHTN&CN".
- Báo cáo không được chứa ghi chú soạn thảo: "lưu ý…", "cần đơn vị chốt…", "nếu có…", "trong nguồn", "nêu để tham khảo", tên tài liệu nội bộ dùng làm nguồn. Ghi chú đối chiếu để ở phiếu kiểm chứng riêng.

## 3a. Không dùng bullet, numbering tự động (bắt buộc)

- Không dùng định dạng danh sách của Word (bullet •, ●, ▪ hay numbering tự động).
- Các ý liệt kê viết thành đoạn văn thường, đầu đoạn gõ tay "- ". Đánh số thì gõ tay "1.", "a)".
- Trong Markdown cứ viết "- " như bình thường. `build_docx.py` tự chuyển các mục này thành đoạn văn thường có "- " gõ tay.
- `check_docx.py` báo lỗi nếu còn đoạn nào dùng numbering của Word hoặc ký hiệu bullet.

## 3b. Quy tắc viết tắt thống nhất (bắt buộc)

- Cụm từ cần viết tắt: lần xuất hiện đầu tiên viết đầy đủ, ngay sau là chữ viết tắt trong ngoặc đơn, ví dụ "Nhà xuất bản Khoa học tự nhiên và Công nghệ (NXB KHTN&CN)".
- Từ đó đến hết văn bản (kể cả phụ lục, bảng biểu) **chỉ dùng chữ viết tắt**, không quay lại viết đầy đủ.
- Không quy ước hai chữ viết tắt cho cùng một cụm từ, và không dùng chữ viết tắt trước khi quy ước.
- Ngoại lệ được phép viết đầy đủ:
  - Phần đầu văn bản (tên cơ quan, Kính gửi, Nơi nhận) và đề ký.
  - Trích dẫn nguyên văn tên văn bản khác.
- Chữ viết tắt thông dụng đã có trong Hướng dẫn 05-HD/VPTW (NQ, BC, QĐ…) không cần quy ước lại.
- Khi soạn: lập danh sách viết tắt ngay từ đầu và thay toàn văn trước khi dựng file. `check_docx.py` báo lỗi khi một cụm từ đã quy ước còn xuất hiện ở dạng đầy đủ.

## 4. Checklist trước khi giao

- [ ] Đúng chế độ (Đảng hoặc NĐ 30) theo người ký.
- [ ] Khổ A4. Lề trên 20, dưới 20, trái 30, phải 15 mm (văn bản Đảng). Với NĐ 30 thì nằm trong khoảng cho phép.
- [ ] Phông Times New Roman, màu đen, không còn phông theme hay chữ màu.
- [ ] Cỡ chữ và kiểu chữ của từng thành phần đúng bảng tham chiếu.
- [ ] Số ký hiệu đúng mẫu của chế độ đã chọn. Ngày dưới 10 và tháng dưới 3 có số 0 phía trước.
- [ ] Không có bullet hay numbering tự động; chỉ dùng "- " gõ tay.
- [ ] Viết tắt thống nhất: cụm từ đã quy ước viết tắt thì phần sau chỉ dùng chữ viết tắt.
- [ ] Không còn ghi chú soạn thảo, thẻ nguồn hay chữ "TODO" trong bản phát hành.
- [ ] Số trang ở giữa phía trên, ẩn ở trang 1.
- [ ] Phụ lục (nếu có): "Phụ lục" và số thứ tự trên một dòng riêng; tiêu đề phụ lục; chỉ dẫn "Kèm theo … số …, ngày …".

## 5. Quy tắc double check (bắt buộc trước khi giao file)

Mọi văn bản dựng bằng skill này phải qua **hai vòng kiểm tra độc lập**. Vòng nào phát hiện lỗi thì sửa, dựng lại, rồi chạy lại từ vòng 1.

**Vòng 1: kiểm tra tự động**
```bash
python3 ~/.claude/skills/van-ban-dang/scripts/check_docx.py "Ten van ban.docx" meta.json
```
- Script kiểm tra: khổ giấy và lề, phông, tiêu đề Đảng hoặc Quốc hiệu, dấu sao, dấu hai chấm sau "Số" (Đảng: không có; NĐ 30: có), quy tắc VHL ("VIỆN HÀN LÂM" một dòng riêng), số 0 trước ngày và tháng, dấu câu ở Nơi nhận, gạch chân "Nơi nhận", T/M – K/T – T/L, chức vụ không in đậm, học hàm học vị trước tên, viết tắt chưa thống nhất, ghi chú soạn thảo còn sót, khối ký đặt trước phụ lục, ngắt dòng ở trang 1 khi in.
- Exit code khác 0 nghĩa là còn lỗi: phải sửa, không được giao.
- Cảnh báo (ô `[...]`, nghi ngắt dòng) phải xem và nêu rõ khi báo người dùng.

**Vòng 2: lưu PDF và soát TỪNG TRANG bằng vision (bắt buộc)**
```bash
python3 ~/.claude/skills/van-ban-dang/scripts/render_pages.py "Ten van ban.docx"
```
- Script lưu PDF cạnh file .docx, cùng tên (ghi đè PDF cũ), rồi render mọi trang thành ảnh PNG. Mỗi ảnh ghép 2 trang liền nhau.
- **Phải mở và xem bằng vision (công cụ Read) toàn bộ ảnh script in ra, theo thứ tự, không bỏ trang nào.** Mỗi lần gọi xem tối đa 8 ảnh; văn bản dài thì xem nhiều lượt cho đến hết.
- Chỉ xem trang đầu, trang ký hay vài trang mẫu là **chưa đạt** vòng 2.
- Từng trang soát:
  - Phần đầu văn bản không bị ngắt dòng sai (trang 1).
  - Đường kẻ dưới tiêu đề Đảng dài vừa bằng chữ.
  - Số trang ở giữa phía trên, ẩn ở trang 1.
  - Không có bullet •, chỉ có "- " gõ tay.
  - Bảng không tràn lề, tiêu đề bảng không bị tách khỏi bảng.
  - Không có dòng mồ côi hay trang trắng.
  - Khối ký và Nơi nhận nằm cùng trang.
  - Phụ lục xoay ngang đúng chỗ.
  - Không còn ký hiệu Markdown hay ghi chú soạn thảo.
- Phát hiện lỗi ở trang nào thì ghi số trang, sửa, dựng lại, rồi chạy lại từ vòng 1.
- Khi báo người dùng, ghi: "đã xem N/N trang", kèm các lỗi đã sửa.

**Vòng 3: kiểm tra nội dung** (với báo cáo, tờ trình, văn bản có số liệu)
- Đối chiếu mọi con số, ngày tháng, số hiệu văn bản viện dẫn với tài liệu nguồn.
- Số liệu không tìm thấy nguồn thì để `[...]` và liệt kê riêng cho người dùng, không tự điền.
- Văn bản gửi ra ngoài hoặc trình cấp trên: giao một reviewer độc lập (model mạnh, ví dụ Opus) đọc lại đối chiếu checklist mục 4 trước khi giao.

Khi báo người dùng, ghi rõ: đã chạy những vòng nào, số lỗi đã sửa, các cảnh báo còn lại.

## Ghép phụ lục vào báo cáo
- Phụ lục (mẫu bảng biểu của cấp trên) phải nằm trong cùng file báo cáo, sau khối chữ ký: `python3 scripts/merge_appendix.py <bao_cao.docx> <phu_luc.docx>` (trang mới, giữ hướng ngang/lề và style của phụ lục, số trang chạy tiếp).
- Chỉ ghép các phụ lục thuộc phạm vi đơn vị; bỏ phần hướng dẫn chung, danh mục phụ lục và các phụ lục/mục không phải báo cáo.
- Ô thuộc phạm vi nhưng chưa có số liệu ghi "chưa có số liệu"; không thuộc phạm vi ghi "–" (nếu mẫu quy định như vậy).
