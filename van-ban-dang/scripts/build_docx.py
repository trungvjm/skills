#!/usr/bin/env python3
"""Dựng .docx văn bản Đảng (05-HD/VPTW 2026) hoặc hành chính (NĐ 30/2020).
Cách dùng: python3 build_docx.py noi_dung.md meta.json output.docx
"""
import sys, json, copy, subprocess, tempfile, os
import re
from docx.shared import RGBColor
from docx.text.paragraph import Paragraph
from docx import Document
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = 'Times New Roman'
C, L, R, J = WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.JUSTIFY

SPEC = {
  'dang': dict(header_size=15, capt=14, coq=14, so=14, date=14, loai=16, ty=14, cv_ty=12, body=14,
               qh=14, cv=14, cv_bold=False, name=14, nn_label=14, nn_items=12, kg=14, page=14,
               margins=(20, 20, 30, 15), indent=10, line_exact=19, tbl=12),
  'nd30': dict(header_size=13, capt=13, coq=13, so=13, date=14, loai=14, ty=14, cv_ty=13, body=14,
               qh=14, cv=14, cv_bold=True, name=14, nn_label=12, nn_items=11, kg=14, page=14,
               margins=(20, 20, 30, 15), indent=10, line_exact=None, tbl=12),
}

def rfonts(el):
    rpr = el.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), FONT)
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]

def sf(run, size=None, bold=None, italic=None, underline=None):
    run.font.name = FONT; rfonts(run._element)
    if size: run.font.size = Pt(size)
    if bold is not None: run.bold = bold
    if italic is not None: run.italic = italic
    if underline is not None: run.underline = underline
    run.font.color.rgb = None

def par(container, text, size, bold=False, italic=False, align=C, underline=False, first=False, after=0):
    p = container.paragraphs[0] if first and container.paragraphs and not container.paragraphs[0].text else container.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(after); pf.first_line_indent = None; pf.line_spacing = 1.0
    if text:
        sf(p.add_run(text), size, bold, italic, underline)
    return p

def no_borders(tb):
    tblPr = tb._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for e in ('left', 'right'):
        el = OxmlElement('w:' + e); el.set(qn('w:w'), '0'); el.set(qn('w:type'), 'dxa'); mar.append(el)
    tblPr.append(mar)
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + e); el.set(qn('w:val'), 'nil'); b.append(el)
    tblPr.append(b)

def fix_widths(tb, ws):
    tb.autofit = False
    tblPr = tb._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    old = tblPr.find(qn('w:tblW'))
    if old is not None: tblPr.remove(old)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(ws) / 635))); tw.set(qn('w:type'), 'dxa'); tblPr.append(tw)
    for gc, w in zip(tb._tbl.tblGrid.findall(qn('w:gridCol')), ws):
        gc.set(qn('w:w'), str(int(w / 635)))
    for row in tb.rows:
        for c, w in zip(row.cells, ws):
            c.width = w

def lines(s):
    return [x for x in (s or '').split('\n') if x.strip()]

def manual_dashes(text):
    """Không dùng bullet/numbering tự động của Word: đổi mọi mục danh sách Markdown
    thành đoạn văn thường bắt đầu bằng gạch đầu dòng gõ tay "- " hoặc "1. "."""
    import re
    out, in_code = [], False
    for ln in text.split('\n'):
        if ln.strip().startswith('```'):
            in_code = not in_code
        if in_code or ln.lstrip().startswith('|'):
            out.append(ln); continue
        m = re.match(r'^\s*[-*+]\s+(.*)$', ln)
        if m:
            out += ['', '\\- ' + m.group(1), '']; continue
        m = re.match(r'^\s*(\d+)[.)]\s+(.*)$', ln)
        if m:
            out += ['', m.group(1) + '\\. ' + m.group(2), '']; continue
        out.append(ln)
    return '\n'.join(out)

PH_RE = re.compile(r'\[[^\[\]]*(?:\.\.\.|…)[^\[\]]*\]')

def red_placeholders(d):
    """Tô đỏ các ô [...] cần điền (cả trong bảng), tách run để chỉ phần ngoặc vuông đỏ."""
    def paras():
        for p in d.paragraphs: yield p
        for t in d.tables:
            for row in t.rows:
                for c in row.cells:
                    for p in c.paragraphs: yield p
    n = 0
    for p in paras():
        for r in list(p.runs):
            txt = r.text
            if not PH_RE.search(txt): continue
            parts, last = [], 0
            for m in PH_RE.finditer(txt):
                if m.start() > last: parts.append((txt[last:m.start()], False))
                parts.append((m.group(), True)); last = m.end()
            if last < len(txt): parts.append((txt[last:], False))
            for seg, red in parts:
                nr = copy.deepcopy(r._r); r._r.addprevious(nr)
                from docx.text.run import Run
                rr = Run(nr, p); rr.text = seg
                if red: rr.font.color.rgb = RGBColor(0xFF, 0, 0); n += 1
            r._r.getparent().remove(r._r)
    return n

def build(md, meta, out):
    mode = meta.get('mode', 'dang'); S = SPEC[mode]
    tmp = tempfile.mkdtemp()
    body_docx = os.path.join(tmp, 'body.docx')
    md_text = open(md, encoding='utf-8').read()
    md_text = md_text.replace('@@LANDSCAPE@@', '\n\n@@LANDSCAPE@@\n\n')
    md_text = manual_dashes(md_text)
    if '@@SIGN@@' in md_text:
        md_text = md_text.replace('@@SIGN@@', '\n\n@@SIGN@@\n\n')
    else:
        md_text = md_text + '\n\n@@SIGN@@\n'
    open(os.path.join(tmp, 'b.md'), 'w', encoding='utf-8').write('@@HEADER@@\n\n' + md_text)
    subprocess.run(['pandoc', os.path.join(tmp, 'b.md'), '-f', 'markdown-smart', '-t', 'docx', '-o', body_docx], check=True)
    d = Document(body_docx)
    for s in d.sections:
        s.page_width, s.page_height = Mm(210), Mm(297)
        t, b, l, r = S['margins']
        s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = Mm(t), Mm(b), Mm(l), Mm(r)
        s.header_distance = Mm(10)
    for st in d.styles:
        try:
            if st.type == 1:
                st.font.name = FONT; st.font.color.rgb = None; rfonts(st.element)
        except Exception:
            pass
    # body paragraphs
    for p in d.paragraphs:
        sn = p.style.name; pf = p.paragraph_format
        if sn.startswith('Heading'):
            lvl = int(sn.split()[-1]) if sn.split()[-1].isdigit() else 1
            pf.space_before = Pt(6); pf.space_after = Pt(6); pf.keep_with_next = True
            p.alignment = C if lvl == 1 else J
            pf.first_line_indent = None if lvl == 1 else Mm(S['indent'])
            for r in p.runs: sf(r, S['body'], True, False)
        else:
            p.alignment = J; pf.first_line_indent = Mm(S['indent']); pf.space_before = Pt(0); pf.space_after = Pt(6)
            if S['line_exact']:
                pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY; pf.line_spacing = Pt(S['line_exact'])
            else:
                pf.line_spacing = 1.15
            for r in p.runs: sf(r, S['body'])
    # tables
    for tb in d.tables:
        tblPr = tb._tbl.tblPr
        bd = OxmlElement('w:tblBorders')
        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            el = OxmlElement('w:' + e); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), '000000'); bd.append(el)
        old = tblPr.find(qn('w:tblBorders'))
        if old is not None: tblPr.remove(old)
        tblPr.append(bd); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, row in enumerate(tb.rows):
            for c in row.cells:
                for p in c.paragraphs:
                    pf = p.paragraph_format
                    pf.space_before = Pt(2); pf.space_after = Pt(2); pf.first_line_indent = None
                    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    for r in p.runs: sf(r, S['tbl'], True if i == 0 else None)

    def find(tag):
        for p in d.paragraphs:
            if p.text.strip() == tag: return p

    # ---------- header block ----------
    hp = find('@@HEADER@@')
    tb = d.add_table(rows=1, cols=2); no_borders(tb); fix_widths(tb, (Mm(92), Mm(73)))
    Lc, Rc = tb.rows[0].cells
    first = True
    for x in lines(meta.get('cap_tren')):
        par(Lc, x.upper(), S['capt'], first=first); first = False
    for x in lines(meta.get('co_quan')):
        par(Lc, x.upper(), S['coq'], bold=True, first=first); first = False
    if mode == 'dang':
        par(Lc, '*', S['coq'])
    else:
        par(Lc, '________', 10)
    par(Lc, meta.get('so_ky_hieu', ''), S['so'])
    if meta.get('cong_van') and meta.get('trich_yeu'):
        for x in lines(meta['trich_yeu']):
            if mode == 'dang': par(Lc, x, S['cv_ty'], italic=True)
            else: par(Lc, x, S['cv_ty'])
    if meta.get('du_thao'):
        par(Lc, meta['du_thao'], 14, italic=True)
    if mode == 'dang':
        par(Rc, 'ĐẢNG CỘNG SẢN VIỆT NAM', S['header_size'], bold=True, underline=True, first=True, after=6)
    else:
        par(Rc, 'CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', S['header_size'], bold=True, first=True)
        par(Rc, 'Độc lập - Tự do - Hạnh phúc', 14, bold=True, underline=True, after=6)
    par(Rc, meta.get('dia_danh_ngay', ''), S['date'], italic=True)
    hp._p.addprevious(tb._tbl)
    anchor = hp
    # title
    if not meta.get('cong_van'):
        t1 = anchor.insert_paragraph_before(); t1.alignment = C; t1.paragraph_format.space_before = Pt(18); t1.paragraph_format.space_after = Pt(0)
        sf(t1.add_run(meta.get('ten_loai', '').upper()), S['loai'], True)
        for x in lines(meta.get('trich_yeu')):
            t = anchor.insert_paragraph_before(); t.alignment = C; t.paragraph_format.space_after = Pt(0)
            sf(t.add_run(x), S['ty'], True)
        t3 = anchor.insert_paragraph_before(); t3.alignment = C; t3.paragraph_format.space_after = Pt(12)
        sf(t3.add_run('-----' if mode == 'dang' else '¯¯¯¯¯¯¯¯¯¯'), S['ty'])
    if meta.get('kinh_gui'):
        kg = meta['kinh_gui']
        p = anchor.insert_paragraph_before(); p.alignment = C; p.paragraph_format.space_before = Pt(12)
        sf(p.add_run('Kính gửi: '), S['kg'], italic=(mode == 'dang'))
        if len(kg) == 1:
            sf(p.add_run(kg[0].lstrip('- ').rstrip(';.') + '.'), S['kg'])
        else:
            for x in kg:
                q = anchor.insert_paragraph_before(); q.alignment = C
                sf(q.add_run(x), S['kg'])
    hp._p.getparent().remove(hp._p)

    # ---------- signature block ----------
    sp = find('@@SIGN@@')
    tb2 = d.add_table(rows=1, cols=2); no_borders(tb2); fix_widths(tb2, (Mm(85), Mm(80)))
    Lc, Rc = tb2.rows[0].cells
    if mode == 'dang':
        par(Lc, 'Nơi nhận:', S['nn_label'], underline=True, align=L, first=True)
    else:
        par(Lc, 'Nơi nhận:', S['nn_label'], bold=True, italic=True, align=L, first=True)
    for x in meta.get('noi_nhan', []):
        par(Lc, x, S['nn_items'], align=L)
    first = True
    if meta.get('quyen_han'):
        par(Rc, meta['quyen_han'].upper(), S['qh'], bold=True, first=True); first = False
    par(Rc, meta.get('chuc_vu', '').upper(), S['cv'], bold=S['cv_bold'], first=first)
    for _ in range(4): par(Rc, '', 14)
    par(Rc, meta.get('ho_ten', ''), S['name'], bold=True)
    # giữ khối chữ ký cùng trang với đoạn nội dung cuối (không để trang chỉ có chữ ký)
    trPr = tb2.rows[0]._tr.get_or_add_trPr()
    if trPr.find(qn('w:cantSplit')) is None:
        trPr.append(OxmlElement('w:cantSplit'))
    prev, kept = sp._p.getprevious(), 0
    while prev is not None and kept < 2:
        if prev.tag == qn('w:p') and ''.join(prev.itertext()).strip():
            Paragraph(prev, sp._parent).paragraph_format.keep_with_next = True; kept += 1
        prev = prev.getprevious()
    sp._p.addprevious(tb2._tbl); sp._p.getparent().remove(sp._p)

    # ---------- landscape marker ----------
    lp = find('@@LANDSCAPE@@')
    if lp is not None:
        new_sectPr = copy.deepcopy(d.sections[-1]._sectPr)
        lp.text = ''
        lp._p.get_or_add_pPr().append(new_sectPr)
        last = d.sections[-1]
        last.orientation = WD_ORIENT.LANDSCAPE
        last.page_width, last.page_height = Mm(297), Mm(210)
        last.top_margin, last.bottom_margin, last.left_margin, last.right_margin = Mm(20), Mm(15), Mm(20), Mm(15)

    # ---------- page numbers: top centre, hidden on page 1 ----------
    for i, sec in enumerate(d.sections):
        sec.different_first_page_header_footer = (i == 0)
        if i > 0:
            sec.header.is_linked_to_previous = True
            continue
        hp2 = sec.header.paragraphs[0]; hp2.alignment = C
        run = hp2.add_run(); sf(run, S['page'])
        for kind, text in (('begin', None), (None, 'PAGE'), ('end', None)):
            if kind:
                fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), kind); run._r.append(fc)
            else:
                it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = text; run._r.append(it)
    # không cho một hàng bảng bị tách sang trang sau
    for tb in d.tables[2:]:
        for row in tb.rows:
            trPr = row._tr.get_or_add_trPr()
            if trPr.find(qn('w:cantSplit')) is None:
                trPr.append(OxmlElement('w:cantSplit'))
    if not meta.get('no_red_placeholders'):
        print('Tô đỏ', red_placeholders(d), 'ô [...] cần điền')
    d.save(out)
    print('OK', out, 'mode=' + mode)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    build(sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8')), sys.argv[3])
