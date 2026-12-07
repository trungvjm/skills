#!/usr/bin/env python3
"""Kiểm tra lại (double check) file .docx đã dựng theo skill van-ban-dang.
Cách dùng: python3 check_docx.py file.docx meta.json
In ra danh sách LỖI / CẢNH BÁO; exit code 1 nếu có lỗi.
Có soffice + pdftotext thì kiểm tra thêm bản in (ngắt dòng ở trang đầu, vị trí khối ký).
"""
import sys, json, re, subprocess, tempfile, os, shutil
from docx import Document
from docx.shared import Mm

errors, warns = [], []
def E(m): errors.append(m)
def W(m): warns.append(m)

def main(path, meta):
    mode = meta.get('mode', 'dang')
    d = Document(path)
    s0 = d.sections[0]
    # 1. khổ giấy, lề
    if abs(s0.page_width - Mm(210)) > Mm(1) or abs(s0.page_height - Mm(297)) > Mm(1):
        E('Trang đầu không phải A4 dọc')
    mm = lambda v: round(v / Mm(1))
    t, b, l, r = mm(s0.top_margin), mm(s0.bottom_margin), mm(s0.left_margin), mm(s0.right_margin)
    if mode == 'dang' and (t, b, l, r) != (20, 20, 30, 15):
        E(f'Lề {t}/{b}/{l}/{r} mm, văn bản Đảng phải là 20/20/30/15')
    if mode == 'nd30' and not (20 <= t <= 25 and 20 <= b <= 25 and 30 <= l <= 35 and 15 <= r <= 20):
        E(f'Lề {t}/{b}/{l}/{r} mm ngoài khoảng NĐ 30')
    if not s0.different_first_page_header_footer:
        E('Chưa ẩn số trang ở trang 1')
    # 2. phông chữ
    bad = set()
    for p in d.paragraphs:
        for rn in p.runs:
            if rn.font.name and rn.font.name != 'Times New Roman': bad.add(rn.font.name)
    for tb in d.tables:
        for row in tb.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    for rn in p.runs:
                        if rn.font.name and rn.font.name != 'Times New Roman': bad.add(rn.font.name)
    if bad: E('Có phông khác Times New Roman: ' + ', '.join(sorted(bad)))
    # 3. khối đầu văn bản (bảng đầu tiên)
    if not d.tables: E('Không thấy khối đầu văn bản'); return
    head = d.tables[0].rows[0].cells
    left = [p.text.strip() for p in head[0].paragraphs if p.text.strip()]
    right = [p.text.strip() for p in head[1].paragraphs if p.text.strip()]
    so = next((x for x in left if x.startswith('Số')), '')
    if mode == 'dang':
        if 'ĐẢNG CỘNG SẢN VIỆT NAM' not in right: E('Thiếu tiêu đề "ĐẢNG CỘNG SẢN VIỆT NAM" ở góc phải')
        if '*' not in left: E('Thiếu dấu sao (*) dưới tên cơ quan ban hành')
        if so.startswith('Số:'): E('Văn bản Đảng: số ký hiệu KHÔNG có dấu hai chấm ("Số 05-BC/NXB")')
        if so and not re.match(r'^Số\s*[\d.\s]*-[A-ZĐa-z]+/[A-ZĐ0-9-]+$', so): W(f'Kiểm tra lại mẫu số ký hiệu: "{so}"')
        if any(x.startswith('CỘNG HÒA') for x in right): E('Văn bản Đảng không dùng Quốc hiệu')
    else:
        if not any(x.startswith('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM') for x in right): E('Thiếu Quốc hiệu')
        if so and not so.startswith('Số:'): E('NĐ 30: số ký hiệu phải có dấu hai chấm ("Số: 15/BC-NXB")')
    # quy tắc VHL
    joined = ' '.join(left)
    if 'VIỆN HÀN LÂM' in joined:
        if mode != 'dang': E('Đơn vị thuộc Viện Hàn lâm phải dùng thể thức Đảng (mode=dang)')
        if left[0] != 'VIỆN HÀN LÂM':
            E('Quy tắc VHL: dòng đầu phải là đúng "VIỆN HÀN LÂM", xuống dòng "KHOA HỌC VÀ CÔNG NGHỆ VIỆT NAM"')
    date = next((x for x in right if 'ngày' in x), '')
    m = re.search(r'ngày\s+(\d+)\s+tháng\s+(\d+)', date)
    if m:
        dd, mo = m.group(1), m.group(2)
        if int(dd) < 10 and len(dd) == 1: E(f'Ngày dưới 10 phải có số 0: "{date}"')
        if int(mo) < 3 and len(mo) == 1: E(f'Tháng dưới 3 phải có số 0: "{date}"')
    # 4. nội dung: sót ghi chú soạn thảo
    text = '\n'.join(p.text for p in d.paragraphs)
    for tb in d.tables:
        for row in tb.rows:
            for c in row.cells: text += '\n' + c.text
    for pat, msg in [(r'@@\w+@@', 'còn marker @@...@@'), (r'\[Nguồn:', 'còn thẻ [Nguồn: ...]'), (r'sources/', 'còn đường dẫn sources/'),
                     (r'TODO|CHƯA XÁC MINH', 'còn TODO/CHƯA XÁC MINH'), (r'\*\*|##', 'còn ký hiệu Markdown')]:
        if re.search(pat, text): E('Bản phát hành ' + msg)
    n_blank = len(re.findall(r'\[\.\.\.%?\]', text))
    if n_blank: W(f'Còn {n_blank} ô [...] chưa điền')
    # 5. nơi nhận và khối ký
    sig = None
    for tb in d.tables[1:]:
        cells = tb.rows[0].cells
        if len(cells) == 2 and cells[0].paragraphs and cells[0].paragraphs[0].text.strip().startswith('Nơi nhận'):
            sig = tb
    if sig is None: E('Không thấy khối "Nơi nhận" và chữ ký'); return
    nn = [p.text.strip() for p in sig.rows[0].cells[0].paragraphs[1:] if p.text.strip()]
    if nn:
        for x in nn[:-1]:
            if not x.endswith(';'): E(f'Nơi nhận phải kết thúc bằng ";": "{x}"')
        if not nn[-1].endswith('.'): E(f'Dòng cuối nơi nhận (lưu) phải kết thúc bằng ".": "{nn[-1]}"')
        if meta.get('cong_van') and not nn[0].startswith('- Như trên'): E('Công văn: dòng đầu Nơi nhận phải là "- Như trên;"')
    lab = sig.rows[0].cells[0].paragraphs[0].runs
    if mode == 'dang' and lab and not lab[0].underline: E('Văn bản Đảng: "Nơi nhận:" phải gạch chân')
    rr = [p for p in sig.rows[0].cells[1].paragraphs if p.text.strip()]
    if mode == 'dang':
        for p in rr:
            t = p.text.strip()
            if re.match(r'^(TM\.|KT\.|TL\.|TUQ\.)', t): E(f'Văn bản Đảng dùng T/M, K/T, T/L (không dùng "{t.split()[0]}")')
        if meta.get('chuc_vu'):
            cv = next((p for p in rr if p.text.strip() == meta['chuc_vu'].upper()), None)
            if cv is not None and any(rn.bold for rn in cv.runs): E('Văn bản Đảng: chức vụ người ký không in đậm')
    name = meta.get('ho_ten', '')
    if re.match(r'^(GS|PGS|TS|ThS|CVCC|KS)\.?\s', name): E('Không ghi học hàm, học vị trước họ tên người ký')
    # 6. thứ tự: khối ký phải nằm trước phụ lục / trang ngang
    body = d.element.body
    idx = list(body).index(sig._tbl)
    for i, el in enumerate(body):
        if i < idx and el.tag.endswith('}p') and el.find('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}sectPr') is not None:
            pass
    if len(d.sections) > 1:
        sect_pos = [i for i, el in enumerate(body) if el.tag.endswith('}p') and el.find('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}sectPr') is not None]
        if sect_pos and idx > sect_pos[0]: E('Khối ký nằm sau phần phụ lục/trang ngang; phải đặt cuối phần nội dung chính')
    # 7. kiểm tra bản in
    soffice = shutil.which('soffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
    if os.path.exists(soffice) and shutil.which('pdftotext'):
        tmp = tempfile.mkdtemp()
        subprocess.run([soffice, '--headless', '--convert-to', 'pdf', '--outdir', tmp, path], capture_output=True)
        pdfs = [f for f in os.listdir(tmp) if f.endswith('.pdf')]
        if pdfs:
            pdf = os.path.join(tmp, pdfs[0])
            p1 = subprocess.run(['pdftotext', '-layout', '-f', '1', '-l', '1', pdf, '-'], capture_output=True, text=True).stdout
            for want in left[:4] + right[:1]:
                if want and want not in p1.replace('  ', ' ') and not any(want in ln for ln in p1.splitlines()):
                    W(f'Trang 1: dòng "{want}" có thể bị ngắt dòng khi in, xem lại')
            print('PDF để soát mắt:', pdf)
    else:
        W('Không có soffice/pdftotext: chưa kiểm tra bản in')

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8')))
    for m in errors: print('LỖI:', m)
    for m in warns: print('CẢNH BÁO:', m)
    print(f'Tổng: {len(errors)} lỗi, {len(warns)} cảnh báo')
    sys.exit(1 if errors else 0)
