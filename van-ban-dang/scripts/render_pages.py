#!/usr/bin/env python3
"""Xuất PDF cạnh file .docx và render TỪNG TRANG thành ảnh PNG để soát bằng vision.
Cách dùng: python3 render_pages.py "Ten van ban.docx" [--dpi 80] [--out thu_muc_anh]
- PDF được lưu cùng thư mục, cùng tên với file .docx (ghi đè bản PDF cũ).
- Ảnh từng trang lưu vào thư mục tạm (hoặc --out), tên p-01.png, p-02.png...
- Gộp 2 trang liền nhau thành 1 ảnh (pair-01-02.png...) để xem nhanh hơn mà vẫn đọc rõ.
In ra danh sách đường dẫn ảnh: mọi ảnh này PHẢI được mở và xem (Read) trước khi giao.
"""
import sys, os, subprocess, shutil, tempfile, glob, argparse

ap = argparse.ArgumentParser()
ap.add_argument('docx'); ap.add_argument('--dpi', type=int, default=80); ap.add_argument('--out')
a = ap.parse_args()
docx = os.path.abspath(a.docx); folder = os.path.dirname(docx)
soffice = shutil.which('soffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
subprocess.run([soffice, '--headless', '--convert-to', 'pdf', '--outdir', folder, docx], check=True, capture_output=True)
pdf = os.path.splitext(docx)[0] + '.pdf'
out = a.out or tempfile.mkdtemp(prefix='vbd-pages-')
os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, '*.png')): os.remove(f)
subprocess.run(['pdftoppm', '-r', str(a.dpi), '-png', pdf, os.path.join(out, 'p')], check=True)
pages = sorted(glob.glob(os.path.join(out, 'p-*.png')))
pairs = []
try:
    from PIL import Image
    for i in range(0, len(pages), 2):
        ims = [Image.open(p) for p in pages[i:i + 2]]
        w = sum(im.width for im in ims) + 20 * (len(ims) - 1); h = max(im.height for im in ims)
        canvas = Image.new('RGB', (w, h), 'white'); x = 0
        for im in ims:
            canvas.paste(im, (x, 0)); x += im.width + 20
        n1 = i + 1; n2 = min(i + 2, len(pages))
        path = os.path.join(out, f'pair-{n1:02d}-{n2:02d}.png'); canvas.save(path); pairs.append(path)
except ImportError:
    mg = shutil.which('magick')
    if mg:
        for i in range(0, len(pages), 2):
            n1 = i + 1; n2 = min(i + 2, len(pages))
            path = os.path.join(out, f'pair-{n1:02d}-{n2:02d}.png')
            subprocess.run([mg, *pages[i:i + 2], '-background', 'white', '-splice', '20x0', '+append', path], check=True)
            pairs.append(path)
    else:
        pairs = pages
print('PDF:', pdf)
print('SỐ TRANG:', len(pages))
print('ẢNH CẦN XEM (theo thứ tự):')
for p in pairs: print(p)
