#!/usr/bin/env python3
"""Ghép file phụ lục (.docx, thường là mẫu bảng biểu ngang) vào cuối báo cáo, sau khối chữ ký.

Cách dùng: merge_appendix.py <bao_cao.docx> <phu_luc.docx> [<out.docx>]
- Phụ lục bắt đầu ở trang mới, giữ hướng trang/lề của file phụ lục (thường là ngang).
- Giữ nguyên định dạng phụ lục: style của phụ lục được sao chép với tiền tố "PL" để không
  đè lên style của báo cáo; đoạn không có style gán style PLNormal (= Normal + docDefaults của phụ lục).
- Chuyển chú thích cuối trang (footnote) của phụ lục sang báo cáo.
- Số trang chạy tiếp theo header của báo cáo (bỏ footer/đánh số lại của phụ lục).
"""
import sys, copy
import docx
from docx.oxml.ns import qn
from lxml import etree

rep_path, app_path = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else rep_path
R = docx.Document(rep_path); A = docx.Document(app_path)
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

# ---------- styles ----------
ast = A.styles.element; rst = R.styles.element
by_id = {s.get(qn('w:styleId')): s for s in ast.findall(qn('w:style'))}
def default_id(kind):
    for s in ast.findall(qn('w:style')):
        if s.get(qn('w:type')) == kind and s.get(qn('w:default')) in ('1', 'true'):
            return s.get(qn('w:styleId'))
a_normal = default_id('paragraph'); a_tblnormal = default_id('table')
copied = {}
def copy_style(sid):
    if sid is None or sid not in by_id: return None
    if sid in copied: return copied[sid]
    new = 'PL' + sid; copied[sid] = new
    s = copy.deepcopy(by_id[sid])
    s.set(qn('w:styleId'), new)
    if s.get(qn('w:default')) is not None: del s.attrib[qn('w:default')]
    nm = s.find(qn('w:name'))
    if nm is not None: nm.set(qn('w:val'), 'PL ' + nm.get(qn('w:val')))
    for tag in ('w:basedOn', 'w:next', 'w:link'):
        e = s.find(qn(tag))
        if e is not None:
            tgt = copy_style(e.get(qn('w:val')))
            if tgt: e.set(qn('w:val'), tgt)
            else: s.remove(e)
    rst.append(s)
    return new
# PLNormal = Normal của phụ lục + docDefaults của phụ lục (để không nhận docDefaults/Normal của báo cáo)
pl_normal = copy_style(a_normal)
ns = rst.find(qn('w:style') + '[@' + qn('w:styleId') + '="%s"]' % pl_normal)
dd = ast.find(qn('w:docDefaults'))
def ensure(parent, tag, before=None):
    e = parent.find(qn(tag))
    if e is None:
        e = etree.SubElement(parent, qn(tag))
    return e
pPr = ns.find(qn('w:pPr'))
if pPr is None:
    pPr = etree.Element(qn('w:pPr')); ns.insert(len(ns.findall(qn('w:name'))) + 3 if False else len(ns), pPr)
rPr = ns.find(qn('w:rPr'))
if rPr is None:
    rPr = etree.SubElement(ns, qn('w:rPr'))
d_rpr = dd.find(qn('w:rPrDefault') + '/' + qn('w:rPr')) if dd is not None else None
d_ppr = dd.find(qn('w:pPrDefault') + '/' + qn('w:pPr')) if dd is not None else None
if d_rpr is not None:
    for ch in d_rpr:
        if rPr.find(ch.tag) is None: rPr.append(copy.deepcopy(ch))
if d_ppr is not None:
    for ch in d_ppr:
        if pPr.find(ch.tag) is None: pPr.append(copy.deepcopy(ch))
sp = pPr.find(qn('w:spacing'))
if sp is None: sp = etree.SubElement(pPr, qn('w:spacing'))
for k, v in (('before', '0'), ('after', '0'), ('line', '240'), ('lineRule', 'auto')):
    if sp.get(qn('w:' + k)) is None: sp.set(qn('w:' + k), v)
ind = pPr.find(qn('w:ind'))
if ind is None: etree.SubElement(pPr, qn('w:ind')).set(qn('w:firstLine'), '0')
for t in ('w:sz', 'w:szCs'):
    if rPr.find(qn(t)) is None: etree.SubElement(rPr, qn(t)).set(qn('w:val'), '24')
if a_tblnormal: copy_style(a_tblnormal)

# ---------- footnotes ----------
def part_by(doc, suffix):
    for rel in doc.part.rels.values():
        if rel.reltype.endswith(suffix): return rel.target_part
def xml_of(part):
    return part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
afp, rfp = part_by(A, '/footnotes'), part_by(R, '/footnotes')
fn_map = {}
if afp is not None and rfp is not None:
    ax, rx = xml_of(afp), xml_of(rfp)
    ids = [int(f.get(qn('w:id'))) for f in rx.findall(qn('w:footnote'))]
    nxt = max(ids + [0]) + 1
    for f in ax.findall(qn('w:footnote')):
        if f.get(qn('w:type')) in ('separator', 'continuationSeparator', 'continuationNotice'): continue
        nf = copy.deepcopy(f); old = f.get(qn('w:id'))
        nf.set(qn('w:id'), str(nxt)); fn_map[old] = str(nxt); nxt += 1
        for p in nf.iter(qn('w:p')):
            ppr = p.find(qn('w:pPr'))
            st = ppr.find(qn('w:pStyle')) if ppr is not None else None
            if st is not None:
                tgt = copy_style(st.get(qn('w:val'))); 
                if tgt: st.set(qn('w:val'), tgt)
        for rs in nf.iter(qn('w:rStyle')):
            tgt = copy_style(rs.get(qn('w:val')))
            if tgt: rs.set(qn('w:val'), tgt)
        rx.append(nf)
    if not hasattr(rfp, '_element'): rfp._blob = etree.tostring(rx, xml_declaration=True, encoding='UTF-8', standalone=True)

# ---------- body ----------
rbody = R.element.body; abody = A.element.body
r_sect = rbody.find(qn('w:sectPr'))
# đoạn ngắt section: giữ thiết lập trang của báo cáo cho phần trước
brk = etree.SubElement(rbody, qn('w:p')); rbody.remove(brk); r_sect.addprevious(brk)
etree.SubElement(brk, qn('w:pPr')).append(copy.deepcopy(r_sect))
a_sect = abody.find(qn('w:sectPr'))
for el in list(abody):
    if el.tag == qn('w:sectPr'): continue
    e = copy.deepcopy(el)
    # style mapping
    for p in e.iter(qn('w:p')):
        ppr = p.find(qn('w:pPr'))
        if ppr is None:
            ppr = etree.Element(qn('w:pPr')); p.insert(0, ppr)
        st = ppr.find(qn('w:pStyle'))
        if st is None:
            st = etree.Element(qn('w:pStyle')); ppr.insert(0, st); st.set(qn('w:val'), pl_normal)
        else:
            st.set(qn('w:val'), copy_style(st.get(qn('w:val'))) or pl_normal)
        sp_in = ppr.find(qn('w:sectPr'))
        if sp_in is not None: ppr.remove(sp_in)
    for ts in e.iter(qn('w:tblStyle')):
        tgt = copy_style(ts.get(qn('w:val')))
        if tgt: ts.set(qn('w:val'), tgt)
    for rs in e.iter(qn('w:rStyle')):
        tgt = copy_style(rs.get(qn('w:val')))
        if tgt: rs.set(qn('w:val'), tgt)
    for fr in e.iter(qn('w:footnoteReference')):
        if fr.get(qn('w:id')) in fn_map: fr.set(qn('w:id'), fn_map[fr.get(qn('w:id'))])
        else: fr.getparent().remove(fr)
    r_sect.addprevious(e)
# section cuối: hướng/lề của phụ lục, header (số trang) của báo cáo, đánh số tiếp
new_sect = copy.deepcopy(r_sect)
for tag in ('w:pgSz', 'w:pgMar'):
    old = new_sect.find(qn(tag)); src = a_sect.find(qn(tag)) if a_sect is not None else None
    if src is not None:
        if old is not None: old.addprevious(copy.deepcopy(src)); new_sect.remove(old)
        else: new_sect.append(copy.deepcopy(src))
tp = new_sect.find(qn('w:titlePg'))
if tp is not None: new_sect.remove(tp)
pn = new_sect.find(qn('w:pgNumType'))
if pn is not None: new_sect.remove(pn)
r_sect.addprevious(new_sect); rbody.remove(r_sect)
R.save(out)
print('merged', app_path, '->', out, '| styles copied:', len(copied), '| footnotes:', len(fn_map))
