"""Generator Laporan Akademik UTS (Format Microsoft Word .docx).

Menyusun laporan akademik lengkap sesuai format konvensional akademik Indonesia:
- Kertas A4 (21 x 29,7 cm), Margin Kiri 4 cm, Atas 4 cm, Kanan 3 cm, Bawah 3 cm.
- Font Times New Roman (Isi 12 pt, Judul BAB 14 pt bold kapital, Subbab 12 pt bold,
  Keterangan gambar/tabel 10 pt, Daftar Pustaka 12 pt APA 7 hanging indent).
- Paragraf Justify, line spacing 1,5, first-line indent 1,25 cm, spacing before/after 0 pt.
- Penomoran halaman 3 bagian: Sampul tanpa nomor, Bagian Awal Romawi kecil (i, ii, ...),
  Bagian Isi s.d. Lampiran angka Arab (1, 2, ...).
- Field dinamis Word TOC (Daftar Isi, Daftar Gambar, Daftar Tabel) yang diperbarui
  secara presisi saat konversi ke PDF melalui Microsoft Word COM.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import docx
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_ROOT / "outputs" / "reports"
VIZ_DIR = PROJECT_ROOT / "outputs" / "visualizations"
SHOTS_DIR = PROJECT_ROOT / "documentation" / "screenshots"
OUT_DOCX = PROJECT_ROOT / "laporan_uts.docx"


def _set_run_font(run, size_pt: float = 12, bold: bool = False, italic: bool = False,
                  font_name: str = "Times New Roman", color_rgb: tuple[int, int, int] = (0, 0, 0)) -> None:
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), font_name)
    rfonts.set(qn("w:hAnsi"), font_name)
    rfonts.set(qn("w:cs"), font_name)
    rfonts.set(qn("w:eastAsia"), font_name)


def _configure_section_a4(section) -> None:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(4.0)
    section.top_margin = Cm(4.0)
    section.right_margin = Cm(3.0)
    section.bottom_margin = Cm(3.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)


def _set_page_number_format(section, fmt: str = "decimal", start: int | None = 1) -> None:
    sectPr = section._sectPr
    for child in list(sectPr):
        if child.tag == qn("w:pgNumType"):
            sectPr.remove(child)
    pg_num = OxmlElement("w:pgNumType")
    pg_num.set(qn("w:fmt"), fmt)
    if start is not None:
        pg_num.set(qn("w:start"), str(start))
    sectPr.append(pg_num)


def _add_field(paragraph, instruction: str, default_text: str = "", size_pt: float = 12, bold: bool = False) -> None:
    r_begin = paragraph.add_run()
    _set_run_font(r_begin, size_pt=size_pt, bold=bold)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    r_begin._r.append(fld_begin)

    r_instr = paragraph.add_run()
    _set_run_font(r_instr, size_pt=size_pt, bold=bold)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    r_instr._r.append(instr)

    r_sep = paragraph.add_run()
    _set_run_font(r_sep, size_pt=size_pt, bold=bold)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    if default_text:
        r_txt = paragraph.add_run(default_text)
        _set_run_font(r_txt, size_pt=size_pt, bold=bold)

    r_end = paragraph.add_run()
    _set_run_font(r_end, size_pt=size_pt, bold=bold)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def _add_footer_page_number(section) -> None:
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    _add_field(p, "PAGE", "1", size_pt=11)


def _configure_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing = 1.5
    pf.first_line_indent = Cm(1.25)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)

    # Heading 1 -> Judul BAB (14 pt bold kapital center, halaman baru)
    h1 = doc.styles["Heading 1"]
    h1.font.name = "Times New Roman"
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0, 0, 0)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.line_spacing = 1.5
    h1.paragraph_format.first_line_indent = Cm(0)
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(12)
    h1.paragraph_format.keep_with_next = True

    # Heading 2 -> Subbab (12 pt bold left)
    h2 = doc.styles["Heading 2"]
    h2.font.name = "Times New Roman"
    h2.font.size = Pt(12)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0, 0, 0)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.line_spacing = 1.5
    h2.paragraph_format.first_line_indent = Cm(0)
    h2.paragraph_format.space_before = Pt(10)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True

    # Heading 3 -> Sub-subbab (12 pt bold left)
    h3 = doc.styles["Heading 3"]
    h3.font.name = "Times New Roman"
    h3.font.size = Pt(12)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0, 0, 0)
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.line_spacing = 1.5
    h3.paragraph_format.first_line_indent = Cm(0)
    h3.paragraph_format.space_before = Pt(6)
    h3.paragraph_format.space_after = Pt(2)
    h3.paragraph_format.keep_with_next = True

    # Pastikan updateFields=true di settings.xml agar Word otomatis memperbarui TOC
    settings = doc.settings.element
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    settings.append(upd)


class AcademicReportBuilder:
    def __init__(self, doc: Document) -> None:
        self.doc = doc
        self.fig_counter = 0
        self.tbl_counter = 0

    def add_chapter(self, title: str, page_break: bool = True) -> None:
        if page_break:
            self.doc.add_page_break()
        p = self.doc.add_paragraph(style="Heading 1")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(12)
        r = p.add_run(title.upper())
        _set_run_font(r, size_pt=14, bold=True)

    def add_front_heading(self, title: str, page_break: bool = True) -> None:
        if page_break:
            self.doc.add_page_break()
        p = self.doc.add_paragraph(style="Heading 1")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(12)
        r = p.add_run(title.upper())
        _set_run_font(r, size_pt=14, bold=True)

    def add_h2(self, text: str) -> None:
        p = self.doc.add_paragraph(style="Heading 2")
        p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        _set_run_font(r, size_pt=12, bold=True)

    def add_h3(self, text: str) -> None:
        p = self.doc.add_paragraph(style="Heading 3")
        p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        _set_run_font(r, size_pt=12, bold=True)

    def add_body(self, text: str, indent: bool = True) -> None:
        p = self.doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.first_line_indent = Cm(1.25) if indent else Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        _set_run_font(r, size_pt=12)

    def add_bullet(self, lead_bold: str, rest: str) -> None:
        p = self.doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r0 = p.add_run("•  ")
        _set_run_font(r0, size_pt=12, bold=True)
        if lead_bold:
            r1 = p.add_run(lead_bold)
            _set_run_font(r1, size_pt=12, bold=True)
        r2 = p.add_run(rest)
        _set_run_font(r2, size_pt=12)

    def add_numbered_item(self, number: int, text: str) -> None:
        p = self.doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r1 = p.add_run(f"{number}. ")
        _set_run_font(r1, size_pt=12, bold=False)
        r2 = p.add_run(text)
        _set_run_font(r2, size_pt=12)

    def add_code_block(self, code_text: str, caption: str | None = None) -> None:
        if caption:
            pc = self.doc.add_paragraph(style="Normal")
            pc.alignment = WD_ALIGN_PARAGRAPH.LEFT
            pc.paragraph_format.first_line_indent = Cm(0)
            pc.paragraph_format.space_before = Pt(6)
            pc.paragraph_format.space_after = Pt(2)
            pc.paragraph_format.keep_with_next = True
            rc = pc.add_run(caption)
            _set_run_font(rc, size_pt=10, bold=True)

        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F6F8"/>')
        cell._tc.get_or_add_tcPr().append(shading)
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            '<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:left w:val="single" w:sz="12" w:space="0" w:color="334155"/>'
            '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            "</w:tcBorders>"
        )
        cell._tc.get_or_add_tcPr().append(tcBorders)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.1
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(code_text)
        _set_run_font(r, size_pt=8.5, font_name="Consolas", color_rgb=(15, 23, 42))

    def add_table(self, title: str, headers: list[str], rows: list[list[Any]],
                  source: str | None = None, col_widths_cm: list[float] | None = None,
                  font_size: float = 9.5) -> None:
        self.tbl_counter += 1
        # Caption di atas tabel dengan SEQ Tabel untuk Daftar Tabel otomatis
        pc = self.doc.add_paragraph(style="Normal")
        pc.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pc.paragraph_format.first_line_indent = Cm(0)
        pc.paragraph_format.line_spacing = 1.15
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(4)
        pc.paragraph_format.keep_with_next = True
        r_pre = pc.add_run("Tabel ")
        _set_run_font(r_pre, size_pt=10, bold=True)
        _add_field(pc, "SEQ Tabel \\* ARABIC", str(self.tbl_counter), size_pt=10, bold=True)
        r_ttl = pc.add_run(f". {title}")
        _set_run_font(r_ttl, size_pt=10, bold=True)

        tbl = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False

        # Border tabel rapi
        tblPr = tbl._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '<w:top w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:left w:val="none"/>'
            '<w:right w:val="none"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
            "</w:tblBorders>"
        )
        tblPr.append(borders)

        # Header row
        hdr_row = tbl.rows[0]
        trPr = hdr_row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:tblHeader"))
        trPr.append(OxmlElement("w:cantSplit"))
        for idx, htxt in enumerate(headers):
            cell = hdr_row.cells[idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[idx])
            cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="1E3A5F"/>'))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.1
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(str(htxt))
            _set_run_font(r, size_pt=font_size, bold=True, color_rgb=(255, 255, 255))

        # Body rows
        for r_idx, row_vals in enumerate(rows):
            row_obj = tbl.rows[r_idx + 1]
            row_obj._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_vals):
                cell = row_obj.cells[c_idx]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                if col_widths_cm:
                    cell.width = Cm(col_widths_cm[c_idx])
                cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg}"/>'))
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.1
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                r = p.add_run(str(val))
                _set_run_font(r, size_pt=font_size)

        if source:
            ps = self.doc.add_paragraph(style="Normal")
            ps.alignment = WD_ALIGN_PARAGRAPH.LEFT
            ps.paragraph_format.first_line_indent = Cm(0)
            ps.paragraph_format.line_spacing = 1.15
            ps.paragraph_format.space_before = Pt(2)
            ps.paragraph_format.space_after = Pt(8)
            rs = ps.add_run(f"Sumber: {source}")
            _set_run_font(rs, size_pt=9.5, italic=True, color_rgb=(71, 85, 105))

    def add_figure(self, image_path: Path, caption: str, source: str, width_cm: float = 13.5) -> None:
        self.fig_counter += 1
        p_img = self.doc.add_paragraph(style="Normal")
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.first_line_indent = Cm(0)
        p_img.paragraph_format.line_spacing = 1.15
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture(str(image_path), width=Cm(width_cm))

        pc = self.doc.add_paragraph(style="Normal")
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.first_line_indent = Cm(0)
        pc.paragraph_format.line_spacing = 1.15
        pc.paragraph_format.space_before = Pt(2)
        pc.paragraph_format.space_after = Pt(2)
        pc.paragraph_format.keep_with_next = True
        r_pre = pc.add_run("Gambar ")
        _set_run_font(r_pre, size_pt=10, bold=True)
        _add_field(pc, "SEQ Gambar \\* ARABIC", str(self.fig_counter), size_pt=10, bold=True)
        r_cap = pc.add_run(f". {caption}")
        _set_run_font(r_cap, size_pt=10, bold=True)

        ps = self.doc.add_paragraph(style="Normal")
        ps.alignment = WD_ALIGN_PARAGRAPH.CENTER
        ps.paragraph_format.first_line_indent = Cm(0)
        ps.paragraph_format.line_spacing = 1.15
        ps.paragraph_format.space_before = Pt(0)
        ps.paragraph_format.space_after = Pt(8)
        rs = ps.add_run(f"Sumber: {source}")
        _set_run_font(rs, size_pt=9.5, italic=True, color_rgb=(71, 85, 105))

    def add_reference(self, text: str) -> None:
        p = self.doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.first_line_indent = Cm(-1.25)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(text)
        _set_run_font(r, size_pt=12)


def build_report() -> Path:
    analysis = json.loads((REPORTS_DIR / "analysis_summary.json").read_text(encoding="utf-8"))
    dq = json.loads((REPORTS_DIR / "data_quality_report.json").read_text(encoding="utf-8"))
    ov = analysis["overview"]
    corr = analysis["popularity_vs_effectiveness"]

    doc = Document()
    _configure_styles(doc)

    # =========================================================================
    # SECTION 1: HALAMAN SAMPUL (TANPA NOMOR HALAMAN)
    # =========================================================================
    sec_cover = doc.sections[0]
    _configure_section_a4(sec_cover)
    sec_cover.different_first_page_header_footer = True

    def add_cover_line(txt: str, size: float = 12, bold: bool = False, space_before: float = 0, space_after: float = 4):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.3
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(txt)
        _set_run_font(r, size_pt=size, bold=bold)

    add_cover_line("LAPORAN UJIAN TENGAH SEMESTER (UTS)", size=14, bold=True, space_before=12, space_after=6)
    add_cover_line("MATA KULIAH PENAMBANGAN DAN PENGOLAHAN DATA", size=12, bold=True, space_after=28)

    add_cover_line(
        "ANALISIS KINERJA HERO DAN DINAMIKA META PADA INDUSTRI GIM DARING\n(STUDI KASUS: OPENDOTA PUBLIC API)",
        size=15,
        bold=True,
        space_before=18,
        space_after=24,
    )

    add_cover_line(
        "Diajukan untuk Memenuhi Persyaratan Ujian Tengah Semester Ganjil\nSemester V Tahun Akademik 2026–2027",
        size=11.5,
        bold=False,
        space_before=8,
        space_after=36,
    )

    add_cover_line("Disusun Oleh:", size=12, bold=True, space_before=24, space_after=6)
    add_cover_line("Abdillah Oktaviandra", size=12, bold=True, space_after=2)
    add_cover_line("NIM: 2401010008", size=12, bold=False, space_after=28)

    add_cover_line("Dosen Pengampu:", size=12, bold=True, space_before=12, space_after=4)
    add_cover_line("Raden Deden Ahmad Hidayat, M.Kom.", size=12, bold=False, space_after=48)

    add_cover_line("PROGRAM STUDI TEKNIK INFORMATIKA / SISTEM INFORMASI", size=12, bold=True, space_before=36, space_after=4)
    add_cover_line("POLITEKNIK MARDIRA INDONESIA", size=14, bold=True, space_after=4)
    add_cover_line("BANDUNG", size=12, bold=True, space_after=4)
    add_cover_line("2026", size=12, bold=True, space_after=0)

    # =========================================================================
    # SECTION 2: BAGIAN AWAL (ROMAWI KECIL: i, ii, iii, ...)
    # =========================================================================
    sec_front = doc.add_section(WD_SECTION.NEW_PAGE)
    _configure_section_a4(sec_front)
    sec_front.different_first_page_header_footer = False
    _set_page_number_format(sec_front, fmt="lowerRoman", start=1)
    _add_footer_page_number(sec_front)

    b = AcademicReportBuilder(doc)

    # Halaman Identitas
    b.add_front_heading("HALAMAN IDENTITAS PROYEK UTS", page_break=False)
    b.add_table(
        "Identitas Proyek dan Tugas Ujian Tengah Semester",
        ["Komponen", "Keterangan"],
        [
            ["Judul Proyek", "Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)"],
            ["Institusi", "Politeknik Mardira Indonesia"],
            ["Mata Kuliah", "Penambangan dan Pengolahan Data"],
            ["Semester / Tahun Akademik", "V (Lima) / Ganjil 2026–2027"],
            ["Jenis Tugas", "Ujian Tengah Semester (UTS) — Take Home via SIAKAD / LMS"],
            ["Dosen Pengampu", "Raden Deden Ahmad Hidayat, M.Kom."],
            ["Nama Mahasiswa / NIM", "Abdillah Oktaviandra / 2401010008"],
            ["Repositori GitHub", "https://github.com/oktaviano1/opendota-hero-analytics"],
            ["Industri & Objek Penelitian", "Industri Gim Daring (Online Gaming Industry) — Dota 2"],
            ["Sumber Data (Non-OLTP)", "OpenDota Public API (/api/heroStats, /api/constants/patch, /api/metadata)"],
            ["Identitas Khusus Penelitian", "Analisis hubungan popularitas dan efektivitas hero serta pembentukan data historis melalui pengumpulan snapshot berkala"],
            ["Tanggal Ekstraksi Data Utama", f"{ov['latest_snapshot_date']} (UTC: {dq['extracted_at_utc']}) — Patch Aktif {ov['active_patch_version']}"],
        ],
        source="Dokumen Administrasi UTS Penambangan dan Pengolahan Data (2026)",
        col_widths_cm=[5.2, 8.8],
        font_size=10,
    )
    b.add_body(
        "Catatan Format Penulisan: Karena tidak tersedia dokumen pedoman tata tulis khusus dari Politeknik Mardira Indonesia saat laporan disusun, penyusunan dokumen ini menerapkan asumsi format akademik konvensional (kertas A4, huruf Times New Roman 12 pt, margin 4-4-3-3 cm, spasi 1,5, rata kiri-kanan, penomoran halaman Romawi kecil untuk bagian awal dan angka Arab untuk bagian isi, serta sitasi APA edisi ke-7). Format ini didokumentasikan sebagai asumsi kerja dan tidak diklaim sebagai pedoman resmi kampus sebelum dikonfirmasi oleh dokumen pedoman institusi.",
        indent=True,
    )

    # Kata Pengantar
    b.add_front_heading("KATA PENGANTAR", page_break=True)
    b.add_body(
        "Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa karena atas rahmat dan karunia-Nya laporan Ujian Tengah Semester (UTS) mata kuliah Penambangan dan Pengolahan Data yang berjudul \"Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)\" dapat diselesaikan secara tuntas, teruji, dan terdokumentasi."
    )
    b.add_body(
        "Proyek ini dirancang bukan sekadar sebagai kajian konseptual, melainkan sebagai implementasi nyata sistem Data Warehouse dan pipeline Extract-Transform-Load (ETL) otomatis yang memanfaatkan sumber data publik non-OLTP dari OpenDota Public API. Seluruh rangkaian ekstraksi data mentah, pembersihan data, validasi kualitas, pemodelan Star Schema pada SQLite, pengujian otomatis, hingga visualisasi analitik dan konfigurasi otomatisasi GitHub Actions dibangun secara terintegrasi agar dapat dijalankan ulang secara konsisten."
    )
    b.add_body(
        "Penulis menyampaikan terima kasih kepada Bapak Raden Deden Ahmad Hidayat, M.Kom. selaku dosen pengampu mata kuliah Penambangan dan Pengolahan Data di Politeknik Mardira Indonesia atas arahan dan rancangan studi kasus UTS yang mendorong eksplorasi arsitektur data di luar sistem transaksional konvensional. Penulis juga mengapresiasi komunitas pengembang OpenDota dan dotaconstants yang menyediakan antarmuka telemetri publik terbuka bagi keperluan riset akademik."
    )
    b.add_body(
        "Penulis menyadari bahwa proyek ini masih memiliki ruang pengembangan, khususnya pada akumulasi deret waktu snapshot lintas-patch jangka panjang yang secara alamiah membutuhkan periode pengumpulan berkelanjutan. Oleh karena itu, saran dan masukan konstruktif sangat penulis harapkan demi penyempurnaan sistem di masa mendatang."
    )
    p_sign = doc.add_paragraph(style="Normal")
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.first_line_indent = Cm(0)
    p_sign.paragraph_format.space_before = Pt(18)
    r_sign = p_sign.add_run("Bandung, 30 November 2026\n\n\nAbdillah Oktaviandra\nNIM: 2401010008")
    _set_run_font(r_sign, size_pt=12)

    # Daftar Isi (Dynamic Word TOC Field)
    b.add_front_heading("DAFTAR ISI", page_break=True)
    p_toc = doc.add_paragraph(style="Normal")
    p_toc.paragraph_format.first_line_indent = Cm(0)
    _add_field(p_toc, 'TOC \\o "1-3" \\h \\z \\u', "Memperbarui Daftar Isi otomatis melalui Microsoft Word...", size_pt=11)

    # Daftar Gambar (Dynamic Word Field)
    b.add_front_heading("DAFTAR GAMBAR", page_break=True)
    p_lof = doc.add_paragraph(style="Normal")
    p_lof.paragraph_format.first_line_indent = Cm(0)
    _add_field(p_lof, 'TOC \\h \\z \\c "Gambar"', "Memperbarui Daftar Gambar otomatis melalui Microsoft Word...", size_pt=11)

    # Daftar Tabel (Dynamic Word Field)
    b.add_front_heading("DAFTAR TABEL", page_break=True)
    p_lot = doc.add_paragraph(style="Normal")
    p_lot.paragraph_format.first_line_indent = Cm(0)
    _add_field(p_lot, 'TOC \\h \\z \\c "Tabel"', "Memperbarui Daftar Tabel otomatis melalui Microsoft Word...", size_pt=11)

    # =========================================================================
    # SECTION 3: BAGIAN ISI (ANGKA ARAB: 1, 2, 3, ...)
    # =========================================================================
    sec_body = doc.add_section(WD_SECTION.NEW_PAGE)
    _configure_section_a4(sec_body)
    sec_body.different_first_page_header_footer = False
    _set_page_number_format(sec_body, fmt="decimal", start=1)
    _add_footer_page_number(sec_body)

    # -------------------------------------------------------------------------
    # BAB I PENDAHULUAN
    # -------------------------------------------------------------------------
    b.add_chapter("BAB I\nPENDAHULUAN", page_break=False)

    b.add_h2("1.1 Latar Belakang")
    b.add_body(
        "Perkembangan industri gim daring (online gaming industry) telah bergeser dari model distribusi perangkat lunak statis menuju layanan berkelanjutan (live-service games) yang terus diperbarui secara berkala. Pada genre kompetitif seperti Multiplayer Online Battle Arena (MOBA), keseimbangan karakter permainan atau hero menjadi faktor strategis yang secara langsung memengaruhi tingkat retensi pemain, keadilan kompetisi, serta keberlanjutan ekosistem turnamen esports. Salah satu judul MOBA paling kompleks di dunia adalah Dota 2, yang memiliki lebih dari seratus hero dengan kombinasi atribut primer, tipe serangan, peran taktis, dan mekanik keterampilan yang saling memengaruhi."
    )
    b.add_body(
        "Setiap kali pengembang merilis pembaruan keseimbangan (balance patch), ekosistem strategi dominan atau metagame (meta) mengalami pergeseran. Tantangan utama bagi analis gim, tim pengembang keseimbangan (game balancing team), maupun analis esports adalah membedakan antara popularitas pemilihan hero (pick rate) dan efektivitas kemenangannya (win rate). Dalam praktik permainan publik, hero yang sangat digemari komunitas belum tentu memberikan peluang kemenangan tinggi, sementara sejumlah hero spesialis dengan frekuensi pemilihan rendah justru mampu mempertahankan tingkat kemenangan superior."
    )
    b.add_body(
        "Untuk menjawab kebutuhan analisis tersebut, diperlukan pendekatan Data Warehouse yang bersumber dari data telemetri publik non-OLTP. Berbeda dengan basis data operasional transaksional (Online Transaction Processing / OLTP) seperti pencatatan penjualan ritel atau sistem kasir, telemetri gim daring dapat diperoleh melalui antarmuka terbuka seperti OpenDota Public API. Namun demikian, endpoint agregat performa hero (/api/heroStats) pada OpenDota hanya menyediakan statistik bergulir jangka pendek terkini dan tidak menyajikan deret waktu historis lintas-patch secara langsung per hero. Kondisi ini mendorong perancangan pipeline ETL otomatis berbasis Python dan GitHub Actions guna membangun Data Warehouse SQLite berpola Star Schema serta membentuk arsip historis melalui mekanisme pengumpulan snapshot berkala."
    )

    b.add_h2("1.2 Identifikasi Masalah")
    b.add_body("Berdasarkan uraian latar belakang di atas, permasalahan utama yang teridentifikasi meliputi:", indent=True)
    b.add_numbered_item(1, "Data mentah yang dihasilkan oleh OpenDota Public API berbentuk JSON semi-terstruktur yang belum siap langsung digunakan untuk analisis multidimensi berbasis atribut hero, peran, waktu pengumpulan, dan versi patch.")
    b.add_numbered_item(2, "Endpoint agregat /api/heroStats tidak menyediakan riwayat performa lintas-patch secara langsung, sehingga pengamatan dinamika meta jangka panjang tidak mungkin dilakukan hanya dari satu kali pengambilan data.")
    b.add_numbered_item(3, "Terdapat nilai kosong (missing values) pada atribut tertentu seperti turn_rate serta keterbatasan data pada bracket Immortal (8_pick bernilai nol) yang memerlukan proses data cleaning, validasi, dan dokumentasi kualitas data secara transparan.")
    b.add_numbered_item(4, "Belum tersedianya kerangka kerja analitik yang memisahkan secara tegas antara popularitas (pick rate) dan efektivitas (win rate) beserta mekanisme penyimpanan snapshot otomatis anti-duplikasi.")

    b.add_h2("1.3 Rumusan Masalah")
    b.add_numbered_item(1, "Bagaimana spesifikasi proses bisnis pemantauan keseimbangan hero dan dinamika meta pada industri gim daring dengan memanfaatkan sumber data non-OLTP dari OpenDota Public API?")
    b.add_numbered_item(2, "Bagaimana merancang dan mengimplementasikan Data Warehouse berbasis Star Schema pada SQLite beserta pipeline ETL Python yang mampu melakukan data cleaning, validasi, dan loading idempoten anti-duplikasi?")
    b.add_numbered_item(3, "Bagaimana merancang mekanisme otomatisasi pengumpulan snapshot berkala menggunakan GitHub Actions untuk membentuk data historis secara berkelanjutan?")
    b.add_numbered_item(4, "Bagaimana hubungan antara popularitas (pick rate) dan efektivitas (win rate) hero Dota 2 serta pola performa berdasarkan atribut primer, peran utama, dan tren harian bawaan API pada Patch 7.42?")

    b.add_h2("1.4 Batasan Masalah")
    b.add_numbered_item(1, "Objek penelitian difokuskan pada seluruh hero aktif Dota 2 yang tersedia pada OpenDota Public API saat pengambilan data (127 hero pada Patch aktif 7.42 yang dirilis 18 November 2026).")
    b.add_numbered_item(2, "Sumber data murni berasal dari endpoint publik gratis non-OLTP OpenDota (/api/heroStats, /api/constants/patch, dan /api/metadata) tanpa mengambil data pribadi pemain individu.")
    b.add_numbered_item(3, "Data Warehouse diimplementasikan menggunakan SQLite 3 agar ringan, portabel, dan dapat diperiksa langsung tanpa ketergantungan server basis data berbayar.")
    b.add_numbered_item(4, "Analisis membedakan secara ketat antara tren harian 7-hari bawaan API (6 hari penuh + 1 hari parsial UTC) dan data historis lintas-hari yang terbentuk dari snapshot koleksi ETL mandiri. Karena koleksi snapshot baru berjalan pada 1 titik tanggal saat laporan disusun (30 November 2026), penelitian tidak menarik kesimpulan perubahan meta lintas-patch jangka panjang dari snapshot mandiri.")

    b.add_h2("1.5 Tujuan Penelitian")
    b.add_numbered_item(1, "Merumuskan spesifikasi proses bisnis analitik keseimbangan permainan pada industri gim daring menggunakan sumber data telemetri publik non-OLTP.")
    b.add_numbered_item(2, "Membangun Data Warehouse SQLite berarsitektur Star Schema (DIM_HERO, DIM_TIME, DIM_PATCH, FACT_HERO_PERFORMANCE, dan FACT_HERO_DAILY_TREND) dengan integritas referensial terverifikasi.")
    b.add_numbered_item(3, "Mengimplementasikan pipeline ETL modular berbahasa Python lengkap dengan error handling, pemantauan rate limit, validasi kualitas data, pengujian otomatis pytest, dan konfigurasi workflow GitHub Actions.")
    b.add_numbered_item(4, "Menghasilkan analisis kuantitatif dan enam visualisasi resolusi tinggi mengenai hubungan popularitas vs efektivitas hero serta strategi pembentukan data historis berbasis snapshot berkala.")

    b.add_h2("1.6 Manfaat Penelitian")
    b.add_bullet("Manfaat Akademis: ", "Menyediakan rujukan implementasi nyata pembangunan Data Warehouse non-OLTP, dimensional modeling, serta praktik rekayasa data modern (modular ETL, automated testing, dan CI/CD scheduling) pada mata kuliah Penambangan dan Pengolahan Data.")
    b.add_bullet("Manfaat Praktis bagi Industri Gim Daring: ", "Menawarkan kerangka evaluasi empat kuadran meta (Meta Dominant, Hidden Gem, Popular Underperformer, dan Niche) yang dapat membantu tim game balancing memprioritaskan penyesuaian patch serta membantu analis esports menyusun strategi drafting berbasis bukti empiris.")

    # -------------------------------------------------------------------------
    # BAB II LANDASAN TEORI
    # -------------------------------------------------------------------------
    b.add_chapter("BAB II\nLANDASAN TEORI", page_break=True)

    b.add_h2("2.1 Industri Gim Daring")
    b.add_body(
        "Industri gim daring mencakup pengembangan, penerbitan, pengoperasian server, serta analitik perilaku pemain pada permainan digital berbasis jaringan internet. Berbeda dari produk perangkat lunak sekali beli, gim daring modern beroperasi dengan model layanan hidup (Games-as-a-Service) yang menggantungkan keberlanjutan pendapatan dan komunitas pada keterlibatan jangka panjang pemain. Pengolahan data telemetri pertandingan menjadi tulang punggung pengambilan keputusan untuk menjaga dinamika permainan tetap menarik, adil, dan kompetitif."
    )

    b.add_h2("2.2 Dota 2")
    b.add_body(
        "Dota 2 merupakan permainan berjenis Multiplayer Online Battle Arena (MOBA) yang dikembangkan dan diterbitkan oleh Valve Corporation. Setiap pertandingan mempertemukan dua tim beranggotakan masing-masing lima pemain (5 lawan 5) yang mengendalikan karakter unik bernama hero untuk menghancurkan struktur utama lawan (Ancient). Setiap hero diklasifikasikan ke dalam empat atribut primer—Strength, Agility, Intelligence, dan Universal—dengan jenis serangan Melee atau Ranged serta kombinasi peran taktis seperti Carry, Support, Initiator, Disabler, Nuker, Durable, dan Escape. Karena setiap pertandingan standar melibatkan tepat sepuluh pemilihan hero unik, jumlah total pertandingan dapat diestimasi secara proporsional dari total pemilihan hero dibagi sepuluh."
    )

    b.add_h2("2.3 OpenDota Public API")
    b.add_body(
        "OpenDota adalah platform analitik sumber terbuka untuk Dota 2 yang memproses berkas replay pertandingan publik maupun profesional menjadi layanan RESTful API berformat JSON. Berdasarkan spesifikasi OpenAPI resmi OpenDota versi 31.1.1 dan endpoint /api/metadata yang diverifikasi secara langsung, akses tingkat gratis tanpa API key menyediakan batas laju 60 permintaan per menit dan 3.000 permintaan per hari, dengan status sisa kuota dikembalikan pada header HTTP X-Rate-Limit-Remaining-Minute dan X-Rate-Limit-Remaining-Day. Karena data disajikan sebagai agregasi telemetri publik dan konstanta statis (dotaconstants) bersifat read-only, OpenDota Public API merupakan representasi sah dari sumber data non-OLTP."
    )

    b.add_h2("2.4 Data Warehouse")
    b.add_body(
        "Menurut Inmon (2005), Data Warehouse merupakan koleksi data yang berorientasi subjek (subject-oriented), terintegrasi (integrated), bervariasi terhadap waktu (time-variant), dan tidak mudah berubah (non-volatile) untuk mendukung proses pengambilan keputusan manajemen. Sementara itu, Kimball dan Ross (2013) menekankan pendekatan pemodelan dimensional melalui Star Schema, yang memisahkan tabel fakta (fact table) berisi ukuran numerik terukur dengan tabel dimensi (dimension table) berisi konteks deskriptif seperti entitas hero, kalender waktu, dan versi patch. Struktur bintang ini mempercepat operasi agregasi analitik (OLAP) serta memudahkan interpretasi oleh analis bisnis."
    )

    b.add_h2("2.5 Extract, Transform, Load (ETL)")
    b.add_body(
        "Pipeline ETL merupakan rangkaian proses rekayasa data yang memindahkan data dari sumber heterogen menuju repositori analitik. Tahap Extract bertugas menarik data mentah dari sumber eksternal (seperti REST API) sembari menjaga keandalan jaringan dan arsip mentah. Tahap Transform mencakup pembersihan, normalisasi format, perhitungan indikator turunan, dan validasi aturan bisnis. Tahap Load memuat hasil transformasi ke dalam tabel dimensi dan fakta pada Data Warehouse dengan menerapkan prinsip idempotensi agar pengulangan eksekusi tidak menimbulkan duplikasi data."
    )

    b.add_h2("2.6 Data Cleaning")
    b.add_body(
        "Data cleaning adalah rangkaian tindakan sistematis untuk mendeteksi, mendokumentasikan, dan menangani ketidaksempurnaan data mentah seperti nilai kosong (missing values), duplikasi entitas, inkonsistensi tipe data, maupun anomali logika numerik (misalnya jumlah kemenangan melebihi jumlah pemilihan). Prinsip penting dalam data cleaning akademik adalah menghindari penghapusan baris secara sembarangan dan mendokumentasikan secara terukur perbandingan kualitas data sebelum dan sesudah pembersihan."
    )

    b.add_h2("2.7 Python")
    b.add_body(
        "Python merupakan bahasa pemrograman serbaguna tingkat tinggi yang dominan dalam ekosistem rekayasa dan penambangan data karena keterbacaan sintaks serta kekayaan pustaka ilmiahnya (Python Software Foundation, 2024). Dalam proyek ini, pustaka requests menangani komunikasi HTTP/REST secara terkendali, pandas dan numpy memproses manipulasi tabular serta komputasi numerik (McKinney, 2022), sqlite3 mengelola transaksi Data Warehouse secara bawaan, matplotlib dan seaborn menghasilkan grafik analitik, serta pytest memverifikasi kebenaran kode secara otomatis."
    )

    b.add_h2("2.8 SQLite")
    b.add_body(
        "SQLite adalah sistem manajemen basis data relasional tertanam (embedded RDBMS) tanpa server terpisah yang menyimpan seluruh skema, tabel, indeks, dan view dalam satu berkas tunggal lintas platform (SQLite Consortium, 2024). Meskipun ringan, SQLite mendukung transaksi ACID penuh, indeks komposit, constraint UNIQUE, klausa UPSERT (ON CONFLICT DO UPDATE), serta penegakan integritas referensial melalui PRAGMA foreign_keys = ON, menjadikannya pilihan ideal untuk Data Warehouse portabel skala proyek penelitian dan otomatisasi CI/CD."
    )

    b.add_h2("2.9 GitHub")
    b.add_body(
        "GitHub merupakan platform kolaborasi pengembangan perangkat lunak berbasis sistem kendali versi terdistribusi Git. Selain menyimpan riwayat perubahan kode sumber secara terstruktur, GitHub menyediakan kontrol akses repositori (Public maupun Private), pengelolaan variabel rahasia (GitHub Secrets), serta integrasi langsung dengan layanan otomatisasi alur kerja."
    )

    b.add_h2("2.10 GitHub Actions")
    b.add_body(
        "GitHub Actions adalah layanan orkestrasi otomatisasi CI/CD bawaan GitHub yang didefinisikan melalui berkas YAML pada direktori .github/workflows/ (GitHub Docs, 2024). Workflow dapat dipicu secara berkala menggunakan ekspresi cron berbasis zona waktu UTC (event schedule) maupun secara manual (workflow_dispatch). Kemampuan ini memungkinkan skrip Python ETL berjalan otomatis setiap hari tanpa memerlukan server virtual pribadi (VPS) yang menyala terus-menerus."
    )

    b.add_h2("2.11 Analisis Key Performance Indicators (KPI)")
    b.add_body(
        "Key Performance Indicators (KPI) adalah ukuran kuantitatif terstandardisasi untuk mengevaluasi pencapaian sasaran bisnis. Pada konteks keseimbangan hero gim MOBA, KPI inti meliputi volume pemilihan (Pick Count), tingkat keterpilihan per pertandingan (Pick Rate), persentase kemenangan (Win Rate), skor dampak efektivitas tertimbang volume (Effectiveness Score), serta stabilitas performa harian (standar deviasi daily win rate)."
    )

    b.add_h2("2.12 Konsep Meta dalam Gim Daring")
    b.add_body(
        "Metagame atau meta merujuk pada konsensus strategi, komposisi tim, dan pilihan hero yang dianggap paling optimal oleh komunitas pemain pada periode patch tertentu. Meta bersifat dinamis dan dipengaruhi oleh perubahan angka keseimbangan (buff/nerf), inovasi strategi pemain profesional, serta adaptasi penangkal (counter-picking) di tingkat publik. Oleh sebab itu, analisis meta yang kuat memadukan pengukuran popularitas, efektivitas kemenangan, dan pencatatan perubahan lintas waktu."
    )

    # -------------------------------------------------------------------------
    # BAB III ANALISIS DAN PERANCANGAN SISTEM
    # -------------------------------------------------------------------------
    b.add_chapter("BAB III\nANALISIS DAN PERANCANGAN SISTEM", page_break=True)

    b.add_h2("3.1 Analisis Industri")
    b.add_body(
        "Industri gim daring dipilih sebagai domain penelitian karena memiliki karakteristik yang sepenuhnya berbeda dari contoh sistem bisnis perkuliahan konvensional (seperti ritel, perbankan, atau logistik). Pada segmen MOBA kompetitif seperti Dota 2, jutaan pertandingan berlangsung setiap minggu di seluruh dunia dan menghasilkan jejak telemetri publik bervolume tinggi. Keberhasilan pengelolaan gim tidak diukur semata-mata dari transaksi penjualan, melainkan dari kualitas keseimbangan permainan (game balance) yang menjaga agar tidak ada segelintir hero yang mendominasi secara tidak adil atau sebaliknya terabaikan sepenuhnya."
    )

    b.add_h2("3.2 Spesifikasi Proses Bisnis")
    b.add_body(
        "Proses bisnis yang dimodelkan adalah Siklus Pemantauan Keseimbangan Permainan dan Analisis Metagame (Game Balance & Metagame Analytics). Siklus ini berjalan melalui lima tahapan terstruktur: (1) pelepasan pembaruan patch resmi oleh pengembang (misalnya Patch 7.42 pada 18 November 2026); (2) akumulasi pertandingan publik dan profesional yang direkam ke layanan analitik publik OpenDota; (3) penarikan snapshot telemetri secara berkala melalui pipeline ETL otomatis; (4) pemetaan kinerja seluruh hero menggunakan matriks popularitas terhadap efektivitas; serta (5) penyusunan umpan balik strategis bagi penyeimbangan patch berikutnya (buff/nerf) maupun persiapan drafting kompetitif."
    )

    b.add_h2("3.3 Analisis Kebutuhan Sistem")
    b.add_bullet("Kebutuhan Fungsional: ", "Sistem mampu mengekstrak data JSON mentah dari OpenDota API dengan kontrol rate limit, membersihkan missing values tanpa penghapusan data hero, memvalidasi aturan numerik dan referensial, memuat data secara idempoten ke SQLite Star Schema, menghitung KPI serta korelasi kuadran meta, dan menghasilkan enam visualisasi PNG resolusi tinggi.")
    b.add_bullet("Kebutuhan Non-Fungsional: ", "Kode bersifat modular dan mudah diuji (pytest), bebas kredensial hardcoded (mendukung environment variable opsional OPENDOTA_API_KEY), memiliki logging terstruktur, tahan terhadap gangguan jaringan sementara melalui mekanisme retry exponential backoff, serta mendukung penjadwalan otomatis GitHub Actions.")

    b.add_h2("3.4 Analisis Sumber Data")
    b.add_body(
        "Berdasarkan pemeriksaan langsung spesifikasi OpenAPI OpenDota v31.1.1 dan pengujian endpoint aktual, ditetapkan tiga endpoint non-OLTP yang saling melengkapi sebagaimana dirangkum pada Tabel 2."
    )
    b.add_table(
        "Spesifikasi Endpoint OpenDota Public API yang Digunakan",
        ["Endpoint", "Metode", "Isi Data Aktual", "Peran dalam Sistem"],
        [
            ["/api/heroStats", "GET", "127 objek hero (metadata statis, pub_pick, pub_win, pro_pick/win/ban, turbo, rank 1–8, serta array 7-hari pub_pick_trend & pub_win_trend)", "Sumber utama dimensi hero, performa agregat, dan tren harian 7-hari bawaan API"],
            ["/api/constants/patch", "GET", "62 catatan versi patch resmi Dota 2 (Patch 6.70 s.d. Patch 7.42 tanggal 2026-11-18)", "Sumber referensi DIM_PATCH dan penentuan versi patch aktif terverifikasi"],
            ["/api/metadata", "GET", "Konfigurasi layanan API (freeCallLimit=3000/hari, freeRateLimit=60/menit)", "Verifikasi kebijakan rate limit secara objektif dari server resmi"],
        ],
        source="OpenDota Public API (https://api.opendota.com/api, diakses 30 November 2026)",
        col_widths_cm=[3.5, 1.5, 5.2, 3.8],
        font_size=9.0,
    )
    b.add_body(
        "Hasil audit sumber data juga mengidentifikasi dua keterbatasan penting: pertama, sebanyak 82 dari 127 hero memiliki nilai null pada atribut turn_rate; kedua, seluruh 127 hero mengembalikan nilai 0 pada kolom 8_pick dan 8_win (bracket Immortal) sebagai dampak pembatasan publikasi data pertandingan peringkat tinggi oleh Valve. Oleh karena itu, perhitungan KPI utama secara sah menggunakan agregat publik menyeluruh (pub_pick dan pub_win), sementara keterbatasan tersebut dicatat secara eksplisit."
    )

    b.add_h2("3.5 Arsitektur Sistem")
    b.add_body(
        "Arsitektur sistem dirancang secara berlapis (layered data pipeline) mulai dari ekstraksi API non-OLTP, penyimpanan mentah (raw layer), pembersihan dan validasi (processed layer), penyimpanan dimensional (SQLite Data Warehouse), hingga lapisan analitik dan visualisasi yang diorkestrasi oleh GitHub Actions. Aliran data menyeluruh disajikan pada Gambar 1."
    )
    b.add_figure(
        SHOTS_DIR / "diagram_arsitektur_sistem.png",
        "Arsitektur Pipeline ETL, SQLite Data Warehouse, dan Orkestrasi GitHub Actions",
        "Perancangan Sistem Proyek UTS OpenDota Hero Analytics (2026)",
        width_cm=13.8,
    )

    b.add_h2("3.6 Perancangan ETL")
    b.add_body(
        "Pipeline ETL dipecah menjadi tujuh modul Python independen pada direktori src/ agar terpisah tanggung jawabnya (separation of concerns): config.py (konfigurasi terpusat dan logging), extract.py (HTTP client dengan jeda minimal 1,2 detik, timeout 30 detik, dan 3 kali retry exponential backoff), transform.py (cleaning, normalisasi, perhitungan KPI, dan laporan kualitas data), validate.py (18 pemeriksaan integritas otomatis), load.py (upsert idempoten ke SQLite), analysis.py (query OLAP dan statistik korelasi), visualization.py (pembuatan 6 grafik 300 DPI), serta main.py sebagai orkestrator utama."
    )
    b.add_body(
        "Rumus KPI utama yang diterapkan pada tahap transformasi meliputi: (1) Win Rate = (Win Count / Pick Count) × 100%, dengan proteksi pembagian nol menghasilkan 0,0%; (2) Pick Rate = (Pick Count / Estimasi Total Pertandingan) × 100%, dengan Estimasi Total Pertandingan = Total Pick Publik / 10 (karena 10 hero dipilih di setiap laga 5v5); (3) Effectiveness Score = (Win Rate − 50) × log10(Pick Count + 1) untuk menimbang efektivitas secara proporsional terhadap volume sampel; serta (4) Klasifikasi 4 Kuadran Meta menggunakan garis batas median Pick Rate dan ambang Win Rate 50%."
    )

    b.add_h2("3.7 Perancangan Data Warehouse")
    b.add_body(
        "Data Warehouse diimplementasikan pada berkas database/warehouse.db menggunakan SQLite 3 dengan penegakan PRAGMA foreign_keys = ON. Sesuai identitas khusus penelitian, perancangan memisahkan secara tegas dua tabel fakta: FACT_HERO_PERFORMANCE menyimpan rekaman snapshot berkala hasil koleksi ETL mandiri dengan grain satu baris per hero per tanggal snapshot per patch aktif (dilindungi constraint UNIQUE(hero_key, time_key, patch_key)), sedangkan FACT_HERO_DAILY_TREND menyimpan tren harian 7-hari bawaan API (pub_pick_trend dan pub_win_trend) dengan penanda is_partial_day = 1 bagi hari berjalan UTC yang belum penuh."
    )

    b.add_h2("3.8 Star Schema")
    b.add_body(
        "Relasi tabel fakta dan tiga tabel dimensi utama (DIM_HERO, DIM_TIME, dan DIM_PATCH) dirancang mengikuti pola Star Schema sebagaimana diilustrasikan pada Gambar 2. Selain itu, ditambahkan tabel audit ETL_EXECUTION_LOG untuk mencatat setiap riwayat eksekusi pipeline serta view analitik VW_HERO_PERFORMANCE_LATEST untuk menyederhanakan kueri BI."
    )
    b.add_figure(
        SHOTS_DIR / "diagram_star_schema.png",
        "Desain Star Schema Data Warehouse OpenDota Hero Analytics pada SQLite",
        "Implementasi DDL data/warehouse/schema.sql (2026)",
        width_cm=13.8,
    )

    b.add_h2("3.9 Data Dictionary")
    b.add_body(
        "Ringkasan struktur tabel inti Data Warehouse beserta kunci dan peran masing-masing tabel ditampilkan pada Tabel 3, sedangkan rincian lengkap setiap kolom seluruh dataset CSV dan tabel basis data terdokumentasi pada berkas documentation/DATA_DICTIONARY.md."
    )
    b.add_table(
        "Ringkasan Data Dictionary Tabel Data Warehouse SQLite",
        ["Nama Tabel", "Jenis", "Kunci Utama & Unik", "Kolom Kunci & Ukuran Utama"],
        [
            ["DIM_HERO", "Dimensi", "PK: hero_key; UK: hero_id", "hero_name, primary_attribute, attack_type, primary_role, roles, role_count, base_health, move_speed"],
            ["DIM_TIME", "Dimensi", "PK: time_key (YYYYMMDD); UK: snapshot_date", "snapshot_date, day, month, year, day_of_week, quarter"],
            ["DIM_PATCH", "Dimensi", "PK: patch_key; UK: patch_id, patch_version", "patch_id, patch_version (mis. 7.42), patch_date"],
            ["FACT_HERO_PERFORMANCE", "Fakta Utama", "PK: performance_key; UK: (hero_key, time_key, patch_key)", "FK(hero_key, time_key, patch_key), pick_count, win_count, loss_count, win_rate, pick_rate, pro_*, turbo_*, effectiveness_score, meta_quadrant"],
            ["FACT_HERO_DAILY_TREND", "Fakta Pendukung", "PK: trend_key; UK: (hero_key, snapshot_time_key, day_offset)", "FK(hero_key, snapshot_time_key, patch_key), day_offset (-6..0), trend_date, daily_pick_count, daily_win_count, daily_win_rate, is_partial_day"],
            ["ETL_EXECUTION_LOG", "Audit", "PK: run_id", "run_timestamp_utc, snapshot_date, active_patch, heroes_extracted, heroes_loaded, trend_rows_loaded, status"],
        ],
        source="data/warehouse/schema.sql & documentation/DATA_DICTIONARY.md (2026)",
        col_widths_cm=[3.6, 2.0, 3.6, 4.8],
        font_size=8.8,
    )

    b.add_h2("3.10 Perancangan Otomatisasi")
    b.add_body(
        "Otomatisasi dirancang melalui berkas .github/workflows/etl.yml pada GitHub Actions. Karena runner GitHub Actions selalu mengacu pada zona waktu Coordinated Universal Time (UTC), jadwal ditetapkan dengan ekspresi cron '0 1 * * *' yang berarti pipeline dieksekusi setiap hari pukul 01:00 UTC atau setara dengan pukul 08:00 WIB (UTC+7). Pemilihan waktu tersebut bertujuan memastikan agregasi harian UTC hari sebelumnya telah stabil di server OpenDota sekaligus memudahkan pemantauan pada pagi hari kerja di Indonesia. Selain jadwal harian, disediakan pemicu manual workflow_dispatch dengan opsi mode live_api maupun cached_raw, eksekusi uji otomatis pytest, pengunggahan artefak (upload-artifact@v4 retensi 30 hari), auto-commit pembaruan snapshot, serta diagnostik log otomatis apabila terjadi kegagalan."
    )

    # -------------------------------------------------------------------------
    # BAB IV IMPLEMENTASI SISTEM
    # -------------------------------------------------------------------------
    b.add_chapter("BAB IV\nIMPLEMENTASI SISTEM", page_break=True)

    b.add_h2("4.1 Lingkungan Pengembangan")
    b.add_body(
        "Sistem dikembangkan dan diuji pada lingkungan Windows 11 dengan spesifikasi perangkat lunak: Python 3.12.8, SQLite 3 (modul standar sqlite3), Git 2.56.1, Microsoft Word (konversi PDF), serta pustaka Python yang dikunci pada requirements.txt (requests 2.34.2, pandas 3.1.1, numpy 2.5.5, matplotlib 3.11.2, seaborn 0.13.2, pytest 9.2.0, PyYAML 6.0.4, python-docx 1.2.0, dan Pillow 13.0.0). Seluruh file proyek dikelompokkan secara terstruktur pada direktori utama opendota-hero-analytics/."
    )

    b.add_h2("4.2 Pengambilan Data API")
    b.add_body(
        "Modul src/extract.py mengimplementasikan kelas OpenDotaClient berbasis requests.Session yang menjaga jeda minimal 1,2 detik antar-permintaan guna menghormati batas 60 permintaan/menit OpenDota, menerapkan timeout 30 detik, serta retry otomatis hingga 3 kali dengan exponential backoff untuk kode status HTTP 429, 5xx, atau gangguan koneksi jaringan. Setiap hasil ekstraksi dibungkus bersama metadata waktu UTC dan WIB lalu disimpan ke data/raw/heroes_raw.json, patches_raw.json, api_metadata_raw.json, serta arsip snapshot harian data/raw/snapshots/heroes_raw_20261130.json sebelum menyentuh tahap transformasi."
    )

    b.add_h2("4.3 Implementasi Data Cleaning")
    b.add_body(
        "Modul src/transform.py melakukan audit kualitas data sebelum dan sesudah pembersihan secara terukur. Tindakan cleaning aktual yang dieksekusi meliputi normalisasi spasi nama hero (localized_name), pemetaan kode atribut primer (str, agi, int, all) menjadi label standar (Strength, Agility, Intelligence, Universal), penyeragaman daftar peran hero dengan pemisah '|', imputasi 82 nilai kosong pada turn_rate menggunakan nilai median non-null (0,8) tanpa menghapus satu pun baris hero, validasi rentang numerik agar win_count tidak melebihi pick_count, serta proteksi pembagian nol pada fungsi _safe_win_rate."
    )

    b.add_h2("4.4 Implementasi Transformasi")
    b.add_body(
        "Setelah bersih, data ditransformasikan menjadi lima dataset CSV saling berhubungan pada direktori data/processed/: heroes_clean.csv (127 baris katalog hero), hero_performance.csv (127 baris metrik kinerja dan KPI kuadran meta), hero_snapshot.csv (akumulasi snapshot berkala dengan mekanisme deduplikasi komposit (snapshot_date, hero_id)), patch_reference.csv (62 versi patch resmi Dota 2), serta hero_daily_trend.csv (889 baris tren 7-hari bawaan API dari 127 hero × 7 hari)."
    )

    b.add_h2("4.5 Implementasi Database")
    b.add_body(
        "Skema Data Warehouse didefinisikan secara deklaratif pada data/warehouse/schema.sql dan dieksekusi oleh src/load.py ke database/warehouse.db. Pengisian tabel dimensi dan tabel fakta menggunakan perintah SQLite ON CONFLICT DO UPDATE (idempotent upsert), sehingga menjalankan pipeline berulang kali pada hari yang sama hanya memperbarui nilai terkini tanpa menambah baris ganda. Integritas relasi diverifikasi otomatis melalui perintah PRAGMA foreign_key_check pada setiap akhir proses loading."
    )

    b.add_h2("4.6 Implementasi ETL Python")
    b.add_body(
        "Orkestrasi menyeluruh dijalankan melalui perintah python -m src.main (atau python scripts/run_pipeline.py). Pipeline mendukung flag --cached-raw untuk uji reproduktibilitas offline tanpa memanggil ulang API. Seluruh jejak proses, kode HTTP, sisa kuota rate limit, hasil 18 pemeriksaan validasi, hingga durasi eksekusi dicatat ke outputs/logs/etl_pipeline.log serta outputs/reports/last_pipeline_run.json."
    )

    b.add_h2("4.7 Implementasi GitHub Repository")
    b.add_body(
        "Repositori kendali versi telah diinisialisasi menggunakan Git pada cabang utama main dan dipublikasikan ke GitHub pada alamat https://github.com/oktaviano1/opendota-hero-analytics lengkap dengan berkas .gitignore yang mengecualikan berkas sementara (__pycache__, .pytest_cache, .env) sekaligus mempertahankan seluruh kode, dataset, skema SQL, database, visualisasi, laporan, dan dokumentasi untuk keperluan reproduktibilitas penilaian UTS. Seluruh riwayat commit tercatat rapi termasuk kontribusi otomatis github-actions[bot] (commit 3719092)."
    )

    b.add_h2("4.8 Implementasi GitHub Actions")
    b.add_body(
        "Berkas workflow .github/workflows/etl.yml telah diimplementasikan dan dieksekusi langsung pada runner Ubuntu di cloud GitHub dengan sembilan langkah terurut: checkout repositori, penyiapan Python 3.12 dengan cache pip, instalasi requirements.txt, eksekusi live pipeline ETL (python -m src.main), verifikasi 10/10 pengujian otomatis (python -m pytest -v tests/test_pipeline.py), pencetakan ringkasan jumlah baris tabel warehouse, pengunggahan artefak (opendota-etl-snapshot-2 berukuran 1,97 MB), auto-commit pembaruan snapshot ke cabang main, serta diagnostik kegagalan apabila terjadi error."
    )

    b.add_h2("4.9 Pengujian Sistem")
    b.add_body(
        "Pengujian dilakukan secara berlapis mencakup eksekusi live lokal (python -m src.main), pengujian re-run idempoten (python -m src.main --cached-raw), 10 kasus uji otomatis pytest pada tests/test_pipeline.py, serta eksekusi langsung pada cloud runner GitHub Actions. Selama implementasi dan pengujian cloud ditemukan dan diperbaiki empat temuan nyata: (1) penghapusan ketergantungan opsional scipy pada korelasi Spearman melalui korelasi Pearson atas peringkat; (2) penyempurnaan bobot font dan posisi label grafik agar bebas peringatan dan tumpang tindih; (3) verifikasi mekanisme retry exponential backoff saat jaringan sempat mengalami connection reset; serta (4) pada GitHub Actions Run #1 (#46367926387) terdeteksi ModuleNotFoundError: No module named 'src' saat menjalankan perintah pytest langsung di Ubuntu, yang segera diperbaiki melalui penambahan pytest.ini (pythonpath = .) dan pemanggilan python -m pytest pada commit 2a8bf35 hingga GitHub Actions Run #2 (#46368166385) lulus 100% berstatus Success dalam 40 detik."
    )

    b.add_h2("4.10 Dokumentasi Screenshot")
    b.add_body(
        "Sebanyak 14 tangkapan layar autentik (termasuk dokumentasi resmi OpenDota API, halaman publik repositori GitHub, dan keberhasilan GitHub Actions Run #2) telah didokumentasikan pada direktori documentation/screenshots/ dan diindeks pada documentation/DAFTAR_SCREENSHOT.md. Gambar 3 dan Gambar 4 menampilkan contoh bukti dokumentasi resmi OpenDota API serta inspeksi langsung basis data SQLite warehouse.db, sementara tangkapan layar pelengkap lainnya disajikan pada bagian Lampiran."
    )
    b.add_figure(
        SHOTS_DIR / "01_dokumentasi_opendota_api.png",
        "Tangkapan Layar Resmi Dokumentasi OpenDota API pada Endpoint GET /heroStats",
        "https://docs.opendota.com/ (diambil langsung melalui browser pada 30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "07_database_sqlite_warehouse.png",
        "Inspeksi Aktual SQLite Data Warehouse (database/warehouse.db) dan Audit Log Idempotensi",
        "Eksekusi Query Live pada database/warehouse.db (30 November 2026)",
        width_cm=13.5,
    )

    # -------------------------------------------------------------------------
    # BAB V HASIL DAN PEMBAHASAN
    # -------------------------------------------------------------------------
    b.add_chapter("BAB V\nHASIL DAN PEMBAHASAN", page_break=True)

    b.add_h2("5.1 Hasil Pengambilan Data")
    b.add_body(
        f"Ekstraksi live terhadap OpenDota Public API berhasil dijalankan pada tanggal {ov['latest_snapshot_date']} pukul {dq['extracted_at_utc']} (13:08:49 WIB) dengan kode respons HTTP 200 untuk ketiga endpoint. Pipeline berhasil menarik data aktual sebanyak {ov['total_heroes']} hero dari /api/heroStats (sisa kuota rate limit: 57 permintaan/menit dan 2.986 permintaan/hari) serta {ov['total_patches_in_dim']} versi patch resmi Dota 2 dari /api/constants/patch dengan patch aktif terbaru adalah Patch {ov['active_patch_version']} (dirilis {ov['active_patch_date']}). Secara kumulatif pada jendela bergulir 7-hari API, tercatat total {ov['total_pub_picks']:,} pemilihan hero publik yang merepresentasikan estimasi {ov['estimated_total_matches']:,.0f} pertandingan 5v5."
    )

    b.add_h2("5.2 Hasil Data Cleaning")
    b.add_body(
        "Audit kualitas data sebelum dan sesudah proses data cleaning dirangkum pada Tabel 4. Hasil menunjukkan bahwa seluruh 82 nilai null pada atribut turn_rate berhasil ditangani secara terkontrol menggunakan imputasi median (0,8) tanpa menghilangkan satu pun entitas hero, sehingga jumlah hero tetap utuh 127 baris dengan nol duplikasi kunci dan nol pelanggaran rentang numerik."
    )
    b.add_table(
        "Perbandingan Kualitas Data Sebelum dan Sesudah Data Cleaning",
        ["Metrik Kualitas Data", "Sebelum Cleaning (Raw API)", "Sesudah Cleaning (Processed)"],
        [
            ["Jumlah Baris Hero", str(dq["before_cleaning"]["total_rows"]), str(dq["after_cleaning"]["total_rows"])],
            ["Jumlah Hero ID Unik", str(dq["before_cleaning"]["unique_hero_ids"]), str(dq["after_cleaning"]["unique_hero_ids"])],
            ["Duplikasi Hero ID", str(dq["before_cleaning"]["duplicate_hero_ids"]), str(dq["after_cleaning"]["duplicate_hero_ids"])],
            ["Kolom dengan Missing Values", str(dq["before_cleaning"]["columns_with_missing"]), str(dq["after_cleaning"]["columns_with_missing"])],
            ["Total Sel Missing (Kolom Terpilih)", f"{dq['before_cleaning']['total_missing_cells_selected']} (kolom turn_rate)", str(dq["after_cleaning"]["total_missing_cells_selected"])],
            ["Anomali win_count > pick_count", str(dq["before_cleaning"]["invalid_win_gt_pick"]), str(dq["after_cleaning"]["invalid_win_gt_pick"])],
            ["Nilai Negatif (pick/win < 0)", str(dq["before_cleaning"]["negative_counts"]), str(dq["after_cleaning"]["negative_counts"])],
            ["Hero dengan 8_pick == 0 (Immortal)", "127 hero (kebijakan API Valve)", "Didokumentasikan (agregasi via pub_pick)"],
        ],
        source="outputs/reports/data_quality_report.json (30 November 2026)",
        col_widths_cm=[6.4, 3.8, 3.8],
        font_size=9.2,
    )

    b.add_h2("5.3 Hasil Data Warehouse")
    b.add_body(
        "Basis data SQLite database/warehouse.db berhasil dibangun dan dimuat penuh sesuai Star Schema dengan hasil: DIM_HERO memuat 127 baris, DIM_TIME memuat 1 baris tanggal snapshot (time_key = 20261130), DIM_PATCH memuat 62 baris versi patch resmi, FACT_HERO_PERFORMANCE memuat 127 baris fakta performa hero pada Patch 7.42, FACT_HERO_DAILY_TREND memuat 889 baris tren 7-hari bawaan API, dan ETL_EXECUTION_LOG mencatat 3 riwayat eksekusi sukses. Pemeriksaan PRAGMA foreign_key_check mengembalikan 0 pelanggaran referensial."
    )

    b.add_h2("5.4 Hasil Pengujian ETL")
    b.add_body(
        "Eksekusi penuh live pipeline selesai dalam 8,10 detik dengan 18/18 aturan validasi data lulus tanpa error. Pengujian ulang (idempotent re-run menggunakan --cached-raw) selesai dalam 4,01 detik dan membuktikan bahwa jumlah baris FACT_HERO_PERFORMANCE tetap 127 dan FACT_HERO_DAILY_TREND tetap 889 (nol duplikasi), sementara seluruh 10 kasus uji otomatis pytest lulus 100% dalam 1,44 detik (lihat Tabel 5)."
    )
    b.add_table(
        "Ringkasan Hasil Pengujian Sistem (pytest & Validasi ETL)",
        ["ID", "Area Pengujian", "Hasil Aktual", "Status"],
        [
            ["TC-01", "Konektivitas & Ekstraksi API OpenDota", "HTTP 200 pada 3 endpoint; 127 hero & 62 patch tersimpan", "BERHASIL"],
            ["TC-02", "Data Cleaning & Audit Kualitas", "82 nilai null turn_rate → 0 null; 5 CSV bersih terbentuk", "BERHASIL"],
            ["TC-03", "Validasi Data & Uji Anomali", "18/18 aturan lulus; anomali buatan memicu DataValidationError", "BERHASIL"],
            ["TC-04", "SQLite Data Warehouse & Foreign Keys", "6 tabel + 1 view aktif; PRAGMA foreign_key_check = 0", "BERHASIL"],
            ["TC-05", "Idempotensi Re-run ETL", "Baris fakta tetap 127 & 889 pada re-run; 0 duplikasi", "BERHASIL"],
            ["TC-06", "Visualisasi PNG 300 DPI", "6 grafik tajam terbentuk dan terverifikasi visual", "BERHASIL"],
            ["TC-07", "Validasi YAML Workflow & Simulasi Lokal", "PyYAML & pytest valid; cron 01:00 UTC (08:00 WIB) aktif", "BERHASIL"],
            ["TC-08", "Runner Cloud GitHub Actions", "Run #2 (#46368166385) Success dalam 40s; 10/10 pytest, artefak 1,97 MB & auto-commit 3719092", "BERHASIL"],
        ],
        source="documentation/PENGUJIAN.md, pytest & GitHub Actions Run #46368166385 (30 November 2026)",
        col_widths_cm=[1.4, 4.4, 5.8, 2.4],
        font_size=9.0,
    )

    b.add_h2("5.5 Hasil Otomatisasi")
    b.add_body(
        "Otomatisasi melalui GitHub Actions pada https://github.com/oktaviano1/opendota-hero-analytics/actions telah terverifikasi berhasil berjalan secara penuh di runner cloud Ubuntu. Setelah perbaikan konfigurasi pythonpath melalui pytest.ini dan perintah python -m pytest pada commit 2a8bf35 (pasca temuan impor modul di Run #1), eksekusi manual workflow_dispatch Run #2 (ID #46368166385) berhasil menuntaskan seluruh 9 langkah dalam total durasi 40 detik (durasi job 35 detik): ekstraksi live OpenDota API, cleaning, 18/18 validasi, loading SQLite Data Warehouse, 10/10 pengujian pytest, unggah artefak opendota-etl-snapshot-2 (1,97 MB), hingga auto-commit pembaruan snapshot (3719092) oleh github-actions[bot]. Selain pemicu manual tersebut, jadwal cron harian '0 1 * * *' UTC (08:00 WIB) telah aktif untuk mengakumulasi snapshot berkala setiap pagi."
    )

    b.add_h2("5.6 Hasil Analisis Hero")
    b.add_body(
        f"Secara keseluruhan, ke-{ov['total_heroes']} hero Dota 2 pada Patch {ov['active_patch_version']} memiliki rata-rata Win Rate sebesar {ov['mean_win_rate']:.2f}% (median {ov['median_win_rate']:.2f}%, standar deviasi {ov['std_win_rate']:.2f}%) serta median Pick Rate sebesar {ov['median_pick_rate']:.2f}%. Berdasarkan pemetaan empat kuadran Popularitas vs Efektivitas, populasi hero terbagi atas {corr['quadrant_counts']['Meta Dominant']} hero Meta Dominant, {corr['quadrant_counts']['Hidden Gem / Specialist']} hero Hidden Gem / Specialist, {corr['quadrant_counts']['Popular Underperformer']} hero Popular Underperformer, dan {corr['quadrant_counts']['Niche / Out-of-Meta']} hero Niche / Out-of-Meta. Nilai korelasi Pearson r = {corr['pearson_r']:.4f} dan Spearman rho = {corr['spearman_rho']:.4f} membuktikan bahwa hubungan antara popularitas dan efektivitas bersifat positif lemah—tingginya minat pemain memilih suatu hero tidak serta-merta menghasilkan tingkat kemenangan yang unggul."
    )

    b.add_h2("5.7 Hasil Analisis Win Rate")
    b.add_body(
        f"Rentang Win Rate aktual membentang dari yang terendah sebesar {ov['min_win_rate']:.2f}% pada {ov['lowest_win_rate_hero']} hingga tertinggi sebesar {ov['max_win_rate']:.2f}% pada {ov['highest_win_rate_hero']}. Tabel 6 menyajikan sepuluh hero dengan efektivitas kemenangan tertinggi pada Patch {ov['active_patch_version']}. Menariknya, delapan di antara sepuluh hero teratas berada pada kuadran Meta Dominant (dipimpin Abaddon 54,77%, Wraith King 54,63%, dan Riki 54,19%), sedangkan dua hero lainnya—Meepo (54,19% pada Pick Rate 2,64%) dan Troll Warlord (53,64% pada Pick Rate 4,94%)—terklasifikasi sebagai Hidden Gem / Specialist karena sangat mematikan di tangan pemain spesialis meski jarang dipilih secara umum."
    )
    b.add_table(
        f"Top 10 Hero Dota 2 Berdasarkan Win Rate (Patch {ov['active_patch_version']})",
        ["No", "Hero", "Atribut", "Win Rate", "Pick Count", "Pick Rate", "Kuadran Meta"],
        [
            [i, r["hero_name"], r["primary_attribute"], f"{r['win_rate']:.2f}%", f"{r['pick_count']:,}", f"{r['pick_rate']:.2f}%", r["meta_quadrant"]]
            for i, r in enumerate(analysis["top10_win_rate"], start=1)
        ],
        source="Query SQLite Data Warehouse (VW_HERO_PERFORMANCE_LATEST, 30 November 2026)",
        col_widths_cm=[0.9, 2.8, 2.0, 1.7, 2.0, 1.6, 3.0],
        font_size=8.8,
    )

    b.add_h2("5.8 Hasil Analisis Pick Rate")
    b.add_body(
        f"Dari sisi popularitas, {ov['most_popular_hero']} menduduki peringkat pertama dengan {ov['most_popular_pick_count']:,} pemilihan (Pick Rate {ov['max_pick_rate']:.2f}% — hadir pada lebih dari seperempat seluruh pertandingan publik), diikuti Lion (22,52%) dan Sniper (20,79%). Namun Tabel 7 menyingkap fenomena kunci: lima dari sepuluh hero terpopuler—yakni Pudge (49,02%), Lion (48,99%), Rubick (48,79%), Invoker (49,34%), dan Windranger (49,85%)—justru mencatat Win Rate di bawah 50% (kuadran Popular Underperformer). Fenomena ini mencerminkan adanya bias kesenangan bermain (fun-factor / comfort pick) dan kompleksitas eksekusi mekanik (seperti Invoker dan Rubick) yang menekan efektivitas pada permainan publik."
    )
    b.add_table(
        f"Top 10 Hero Dota 2 Berdasarkan Pick Count dan Pick Rate (Patch {ov['active_patch_version']})",
        ["No", "Hero", "Atribut", "Pick Count", "Pick Rate", "Win Rate", "Kuadran Meta"],
        [
            [i, r["hero_name"], r["primary_attribute"], f"{r['pick_count']:,}", f"{r['pick_rate']:.2f}%", f"{r['win_rate']:.2f}%", r["meta_quadrant"]]
            for i, r in enumerate(analysis["top10_pick_count"], start=1)
        ],
        source="Query SQLite Data Warehouse (VW_HERO_PERFORMANCE_LATEST, 30 November 2026)",
        col_widths_cm=[0.9, 2.8, 2.0, 2.0, 1.6, 1.7, 3.0],
        font_size=8.8,
    )

    b.add_h2("5.9 Hasil Dinamika Meta")
    b.add_body(
        "Sesuai prinsip kejujuran metodologis, evaluasi dinamika meta dibedakan menjadi dua lapisan. Pertama, pada lapisan data historis snapshot mandiri (FACT_HERO_PERFORMANCE), baru terkumpul 1 tanggal snapshot (30 November 2026), sehingga perubahan meta lintas-patch jangka panjang belum dapat disimpulkan dari snapshot mandiri saja. Akumulasi lintas-hari dan lintas-patch akan terbentuk otomatis seiring eksekusi harian workflow GitHub Actions."
    )
    b.add_body(
        "Kedua, pada lapisan tren harian jangka pendek bawaan API (FACT_HERO_DAILY_TREND, 6 hari penuh 24–29 November 2026 dengan mengecualikan hari berjalan parsial 30 November 2026), ditemukan dua pola penting: (a) stabilitas harian tertinggi pada hero bervolume besar ditunjukkan oleh Jakiro (standar deviasi daily win rate 0,0710%), Primal Beast (0,1020%), Crystal Maiden (0,1059%, rata-rata WR 52,50%), Pudge (0,1061%), dan Necrophos (0,1137%); serta (b) lonjakan perubahan jangka pendek tampak tajam pada Phantom Assassin yang turun dari 54,58% pada 24 November 2026 menjadi stabil di kisaran 50,2%–50,7% pada 25–29 November 2026, mengindikasikan penyesuaian keseimbangan cepat (hotfix/sub-patch) atau adaptasi counter-pick komunitas di awal siklus Patch 7.42."
    )

    b.add_h2("5.10 Interpretasi Visualisasi")
    b.add_body(
        "Berikut disajikan keenam visualisasi analitik resolusi 300 DPI hasil modul src/visualization.py beserta interpretasi akademis masing-masing grafik."
    )

    b.add_figure(
        VIZ_DIR / "01_top10_pick_count.png",
        "Top 10 Hero Dota 2 Berdasarkan Pick Count pada Patch 7.42",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.5,
    )
    b.add_body(
        "Interpretasi Gambar 5: Pudge (Strength) mendominasi popularitas jauh di atas hero lain dengan 948.767 pemilihan (Pick Rate 27,0%), disusul Lion (Intelligence, 789.915) dan Sniper (Agility, 729.178). Keempat kategori atribut primer terwakili dalam sepuluh besar, dengan Intelligence mendominasi secara jumlah (4 hero: Lion, Rubick, Invoker, Witch Doctor). Hal ini menunjukkan bahwa preferensi publik tidak terkonsentrasi pada satu atribut saja, melainkan pada hero yang memiliki gaya bermain ikonik."
    )

    b.add_figure(
        VIZ_DIR / "02_top10_win_rate.png",
        "Top 10 Hero Dota 2 Berdasarkan Win Rate pada Patch 7.42",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.5,
    )
    b.add_body(
        "Interpretasi Gambar 6: Abaddon (54,77%) dan Wraith King (54,63%) memimpin efektivitas kemenangan dengan dukungan volume pemilihan tinggi (masing-masing di atas 460 ribu pick), menandakan dominasi hero berdaya tahan tinggi (sustain/revive) pada Patch 7.42. Warna biru pada Meepo (54,19%) dan Troll Warlord (53,64%) memvisualisasikan temuan Hidden Gem—efektivitas tinggi pada volume pemilihan di bawah median yang rawan disalahartikan apabila analis hanya melihat peringkat Win Rate tanpa mempertimbangkan Pick Rate."
    )

    b.add_figure(
        VIZ_DIR / "03_pick_rate_vs_win_rate_comparison.png",
        "Perbandingan Pick Rate dan Win Rate pada 15 Hero Terpopuler (Patch 7.42)",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.5,
    )
    b.add_body(
        "Interpretasi Gambar 7: Grafik sumbu ganda memperlihatkan divergensi yang tajam antara batang popularitas (biru) dan garis efektivitas (merah). Pudge dan Lion memiliki batang Pick Rate tertinggi (27,0% dan 22,5%) namun garis Win Rate keduanya berada di bawah garis putus-putus keseimbangan 50%. Sebaliknya, Riki (PR 15,7%), Abaddon (PR 15,2%), Shadow Shaman (PR 15,1%), dan Crystal Maiden (PR 14,4%) mencatat lonjakan efektivitas nyata antara 52,5% hingga 54,8%. Bagi analis esports, kelompok kedua ini merupakan kandidat prioritas tinggi pada fase draft."
    )

    b.add_figure(
        VIZ_DIR / "04_scatter_popularity_vs_effectiveness.png",
        "Scatter Plot Pemetaan Popularitas (Pick Rate) vs Efektivitas (Win Rate) dalam 4 Kuadran Meta",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.5,
    )
    b.add_body(
        "Interpretasi Gambar 8: Pemetaan empat kuadran menegaskan identitas utama penelitian ini. Sebaran titik memperlihatkan korelasi lemah (Pearson r = 0,3079) di mana 35 hero berada di Kuadran I (Meta Dominant: Abaddon, Riki, Wraith King, Phantom Assassin, Earthshaker, Sniper), 18 hero di Kuadran II (Hidden Gem: Meepo, Troll Warlord), 29 hero di Kuadran IV (Popular Underperformer: Pudge, Lion, Rubick, serta ekstrem bawah Nature's Prophet 41,88%), dan 45 hero di Kuadran III (Niche / Out-of-Meta: Huskar). Bagi tim game balancing, hero di sudut kanan atas (Abaddon, Riki) adalah kandidat evaluasi nerf, sedangkan hero di kuadran kiri bawah hingga bawah kanan (Nature's Prophet, Lina, Huskar) merupakan kandidat evaluasi buff."
    )

    b.add_figure(
        VIZ_DIR / "05_snapshot_trend_meta_dynamics.png",
        "Dinamika Performa Hero: Pemisahan Tren Harian 6-Hari Bawaan API (Panel A) vs Akumulasi Snapshot Mandiri (Panel B)",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.8,
    )
    b.add_body(
        "Interpretasi Gambar 9: Panel A memvisualisasikan pergerakan daily win rate selama 6 hari penuh terakhir (24–29 November 2026) untuk lima hero terpopuler dari data asli API. Terlihat stabilitas tinggi pada Pudge (~49,0%) dan Sniper (naik perlahan dari 50,3% ke 50,8%), serta koreksi tajam pada Phantom Assassin dari 54,6% (24 Nov) menjadi 50,3% (25 Nov). Panel B secara transparan menampilkan bahwa arsip snapshot mandiri di DIM_TIME saat ini baru memiliki satu titik tanggal (2026-11-30, 127 hero, Patch 7.42), sehingga menjadi baseline awal bagi akumulasi historis otomatis harian melalui GitHub Actions."
    )

    b.add_figure(
        VIZ_DIR / "06_performance_by_attribute_and_role.png",
        "Perbandingan Distribusi Win Rate Berdasarkan Atribut Primer (Panel A) dan Peran Utama (Panel B)",
        "Olahan SQLite Data Warehouse dari OpenDota Public API (Snapshot 2026-11-30)",
        width_cm=13.8,
    )
    b.add_body(
        "Interpretasi Gambar 10: Pada Panel A, rata-rata Win Rate antar-atribut primer relatif berimbang di kisaran 49,45%–49,70% (Universal tertinggi 49,70% dengan dispersi paling lebar dari Abaddon 54,77% hingga Nature's Prophet 41,88%; diikuti Intelligence 49,54%, Agility 49,50%, dan Strength 49,45%). Pada Panel B, pengelompokan berdasarkan peran utama (primary_role) mengungkap bahwa peran Support (n = 38) merupakan satu-satunya kategori dengan rata-rata Win Rate melampaui 50% (50,13%), diikuti Disabler (49,82%), Initiator (49,60%), dan Carry (49,36%, n = 66), sedangkan Nuker (47,65%, n = 5) mencatat rata-rata terendah. Temuan ini mengindikasikan bahwa pada Patch 7.42, dampak utilitas dan kendali tim dari peran Support memberikan kontribusi kemenangan kolektif yang lebih konsisten."
    )

    b.add_h2("5.11 Evaluasi Sistem")
    b.add_body(
        "Secara teknis, sistem berhasil memenuhi seluruh persyaratan utama UTS: industri spesifik non-perkuliahan (gim daring), sumber data non-OLTP (OpenDota Public API), Data Warehouse Star Schema pada SQLite bebas pelanggaran referensial, pipeline ETL Python modular yang idempoten dan teruji 10/10 pytest, serta workflow GitHub Actions yang valid. Keunggulan utama pendekatan ini dibandingkan analisis statistik hero satu kali (one-off analysis) adalah terbangunnya fondasi data historis lintas-waktu melalui arsip raw snapshots dan FACT_HERO_PERFORMANCE yang terus bertambah otomatis tanpa duplikasi. Implikasi bisnisnya bagi industri gim daring meliputi percepatan deteksi anomali keseimbangan pasca-patch, klasifikasi prioritas buff/nerf berbasis empat kuadran, serta transparansi evaluasi data publik."
    )

    # -------------------------------------------------------------------------
    # BAB VI PENUTUP
    # -------------------------------------------------------------------------
    b.add_chapter("BAB VI\nPENUTUP", page_break=True)

    b.add_h2("6.1 Kesimpulan")
    b.add_numbered_item(1, "Proses bisnis pemantauan keseimbangan hero dan dinamika meta pada industri gim daring (studi kasus Dota 2) berhasil dimodelkan secara utuh menggunakan sumber data telemetri publik non-OLTP dari OpenDota Public API (/api/heroStats, /api/constants/patch, dan /api/metadata).")
    b.add_numbered_item(2, "Data Warehouse SQLite (database/warehouse.db) berarsitektur Star Schema (DIM_HERO, DIM_TIME, DIM_PATCH, FACT_HERO_PERFORMANCE, FACT_HERO_DAILY_TREND, dan ETL_EXECUTION_LOG) berhasil diimplementasikan dan dimuat secara idempoten dengan 0 pelanggaran foreign key serta 100% kelulusan pada 18 validasi data dan 10 pengujian otomatis pytest.")
    b.add_numbered_item(3, "Proses data cleaning nyata berhasil menangani 82 nilai kosong pada kolom turn_rate tanpa menghapus baris hero, menormalisasi atribut/peran 127 hero, serta mendokumentasikan keterbatasan data bracket Immortal (8_pick = 0).")
    b.add_numbered_item(4, "Analisis empiris pada Patch 7.42 (35.079.642 pick publik) membuktikan korelasi lemah antara popularitas dan efektivitas (Pearson r = 0,3079; Spearman rho = 0,3523). Pudge adalah hero terpopuler (Pick Rate 27,05%) namun kurang efektif (Win Rate 49,02% — Popular Underperformer), Abaddon mencatat Win Rate tertinggi (54,77% — Meta Dominant), Meepo menjadi Hidden Gem utama (54,19% pada Pick Rate 2,64%), dan peran Support memimpin rata-rata Win Rate (50,13%).")
    b.add_numbered_item(5, "Workflow GitHub Actions (.github/workflows/etl.yml) dengan jadwal harian 01:00 UTC (08:00 WIB) dan workflow_dispatch telah dipublikasikan pada https://github.com/oktaviano1/opendota-hero-analytics dan terbukti berhasil berjalan penuh pada Run #2 (#46368166385) dalam 40 detik beserta unggahan artefak 1,97 MB dan auto-commit snapshot.")

    b.add_h2("6.2 Saran")
    b.add_numbered_item(1, "Membiarkan jadwal harian GitHub Actions (01:00 UTC / 08:00 WIB) tetap aktif selama minimal 30 hari hingga melintasi pergantian patch baru (misalnya Patch 7.42 ke 7.43) agar arsip snapshot historis pada FACT_HERO_PERFORMANCE semakin kaya untuk analisis tren lintas-patch.")
    b.add_numbered_item(2, "Setelah terkumpul minimal 30 hari snapshot atau melewati pergantian patch baru (misalnya Patch 7.42 ke 7.43), analisis dapat dikembangkan lebih lanjut menggunakan uji statistik perubahan delta Win Rate dan Pick Rate lintas-patch.")
    b.add_numbered_item(3, "Pengembangan lanjutan dapat menambahkan dasbor interaktif (misalnya Streamlit atau Metabase) yang terhubung langsung ke view VW_HERO_PERFORMANCE_LATEST serta mengintegrasikan analisis sinergi/counter-pick dari endpoint /heroes/{hero_id}/matchups.")

    # -------------------------------------------------------------------------
    # DAFTAR PUSTAKA (APA 7th Edition — 100% Verifiable Real References)
    # -------------------------------------------------------------------------
    b.add_chapter("DAFTAR PUSTAKA", page_break=True)
    refs = [
        "GitHub Docs. (2024). Understanding GitHub Actions and workflow syntax for GitHub Actions. GitHub, Inc. https://docs.github.com/en/actions",
        "Inmon, W. H. (2005). Building the data warehouse (4th ed.). Wiley Publishing.",
        "Kimball, R., & Ross, M. (2013). The data warehouse toolkit: The definitive guide to dimensional modeling (3rd ed.). John Wiley & Sons.",
        "McKinney, W. (2022). Python for data analysis: Data wrangling with pandas, NumPy, and Jupyter (3rd ed.). O'Reilly Media.",
        "OpenDota. (2026). OpenDota API documentation (OpenAPI Specification v31.1.1). https://docs.opendota.com/",
        "OpenDota Contributors. (2026). dotaconstants: Static Dota 2 game constants repository. GitHub. https://github.com/odota/dotaconstants",
        "Python Software Foundation. (2024). Python 3.12 documentation and sqlite3 DB-API 2.0 interface. https://docs.python.org/3/",
        "SQLite Consortium. (2024). SQLite documentation: SQLite foreign key support and UPSERT syntax. https://www.sqlite.org/docs.html",
        "Valve Corporation. (2026). Dota 2 official game updates and patch notes. https://www.dota2.com/",
    ]
    for ref in refs:
        b.add_reference(ref)

    # -------------------------------------------------------------------------
    # LAMPIRAN
    # -------------------------------------------------------------------------
    b.add_chapter("LAMPIRAN", page_break=True)

    b.add_h2("Lampiran A. Struktur Folder Proyek Final")
    b.add_figure(
        SHOTS_DIR / "05_struktur_folder_proyek.png",
        "Struktur Direktori Lengkap Proyek opendota-hero-analytics",
        "Inspeksi Direktori Workspace Proyek (30 November 2026)",
        width_cm=13.5,
    )

    b.add_h2("Lampiran B. Bukti Eksekusi Pipeline ETL, Dataset Raw, dan Cleaning")
    b.add_figure(
        SHOTS_DIR / "02_proses_pengambilan_data_etl.png",
        "Log Eksekusi Live Pipeline ETL dan Verifikasi Re-run Idempoten",
        "outputs/logs/etl_pipeline.log & last_pipeline_run.json (30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "03_dataset_mentah_heroes_raw.png",
        "Isi Metadata dan Sampel Respons JSON Mentah (data/raw/heroes_raw.json)",
        "OpenDota Public API Raw Snapshot (30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "04_dataset_cleaning_csv.png",
        "Ringkasan Data Quality dan Pratinjau Dataset CSV Hasil Cleaning",
        "data/processed/heroes_clean.csv & hero_performance.csv (30 November 2026)",
        width_cm=13.5,
    )

    b.add_h2("Lampiran C. Kode Sumber Penting dan Struktur Tabel Data Warehouse")
    b.add_figure(
        SHOTS_DIR / "06_kode_python_etl.png",
        "Cuplikan Kode Sumber Python ETL (src/extract.py dan src/load.py)",
        "Source Code Proyek opendota-hero-analytics (2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "08_struktur_tabel_data_warehouse.png",
        "Struktur Kolom dan Kunci Star Schema (PRAGMA table_info)",
        "database/warehouse.db (30 November 2026)",
        width_cm=13.5,
    )

    b.add_h2("Lampiran D. Konfigurasi GitHub Actions, Repositori Git, dan Pengujian pytest")
    b.add_figure(
        SHOTS_DIR / "11_workflow_github_actions_yaml.png",
        "Konfigurasi Lengkap Workflow GitHub Actions (.github/workflows/etl.yml)",
        ".github/workflows/etl.yml (2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "10_repository_git_dan_status.png",
        "Tampilan Langsung Repositori Publik GitHub (https://github.com/oktaviano1/opendota-hero-analytics)",
        "https://github.com/oktaviano1/opendota-hero-analytics (diambil langsung 30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "14_github_actions_run_berhasil.png",
        "Bukti Keberhasilan Eksekusi GitHub Actions Run #2 (#46368166385 — Status Success, 40s, Artefak 1,97 MB)",
        "https://github.com/oktaviano1/opendota-hero-analytics/actions/runs/46368166385 (30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "12_hasil_pengujian_pytest_dan_idempotensi.png",
        "Hasil Pengujian Otomatis pytest (10/10 Lulus) dan Uji Idempotensi Lokal",
        "Output pytest -v tests/test_pipeline.py (30 November 2026)",
        width_cm=13.5,
    )

    b.add_h2("Lampiran E. Galeri Visualisasi dan Ringkasan Akhir Proyek")
    b.add_figure(
        SHOTS_DIR / "09_hasil_visualisasi_analisis.png",
        "Galeri Keenam Grafik Visualisasi Analitik 300 DPI",
        "outputs/visualizations/*.png (30 November 2026)",
        width_cm=13.5,
    )
    b.add_figure(
        SHOTS_DIR / "13_ringkasan_hasil_akhir_proyek.png",
        "Dasbor Ringkasan Hasil Akhir Proyek UTS OpenDota Hero Analytics",
        "Ringkasan Terverifikasi Proyek UTS (30 November 2026)",
        width_cm=13.5,
    )

    b.add_h2("Lampiran F. Cuplikan Skema SQL Data Warehouse dan Panduan Link GitHub")
    schema_snippet = "\n".join(
        (PROJECT_ROOT / "data" / "warehouse" / "schema.sql").read_text(encoding="utf-8").splitlines()[:58]
    )
    b.add_code_block(schema_snippet, caption="Cuplikan DDL data/warehouse/schema.sql (DIM_HERO, DIM_TIME, DIM_PATCH):")
    b.add_body(
        "Link Repositori GitHub: https://github.com/oktaviano1/opendota-hero-analytics (Tab Actions: https://github.com/oktaviano1/opendota-hero-analytics/actions). Repositori publik ini memuat seluruh source code Python ETL, dataset mentah dan hasil cleaning, database SQLite warehouse.db, workflow .github/workflows/etl.yml, 6 grafik visualisasi PNG, 13 screenshot bukti, serta dokumentasi teknis lengkap.",
        indent=False,
    )

    doc.save(OUT_DOCX)
    print(f"Successfully generated {OUT_DOCX} ({OUT_DOCX.stat().st_size / 1024:.1f} KB)")
    return OUT_DOCX


if __name__ == "__main__":
    build_report()
