"""DOCX Resume Generator using python-docx."""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE


def generate_docx(data: dict, output_path: str) -> None:
    """Generate a professional DOCX resume from the provided data."""
    doc = Document()

    # Set margins
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # Create custom styles
    styles = doc.styles

    # Name style
    name_style = styles.add_style('ResumeName', WD_STYLE_TYPE.PARAGRAPH)
    name_style.font.name = 'Times New Roman'
    name_style.font.size = Pt(18)
    name_style.font.bold = True
    name_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_style.paragraph_format.space_after = Pt(2)

    # Contact style
    contact_style = styles.add_style('ContactInfo', WD_STYLE_TYPE.PARAGRAPH)
    contact_style.font.name = 'Times New Roman'
    contact_style.font.size = Pt(10)
    contact_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact_style.paragraph_format.space_after = Pt(6)

    # Section header style
    section_style = styles.add_style('SectionHeader', WD_STYLE_TYPE.PARAGRAPH)
    section_style.font.name = 'Times New Roman'
    section_style.font.size = Pt(12)
    section_style.font.bold = True
    section_style.paragraph_format.space_before = Pt(12)
    section_style.paragraph_format.space_after = Pt(6)

    # Job title style
    job_title_style = styles.add_style('JobTitle', WD_STYLE_TYPE.PARAGRAPH)
    job_title_style.font.name = 'Times New Roman'
    job_title_style.font.size = Pt(11)
    job_title_style.font.bold = True
    job_title_style.paragraph_format.space_after = Pt(1)

    # Job details style
    job_details_style = styles.add_style('JobDetails', WD_STYLE_TYPE.PARAGRAPH)
    job_details_style.font.name = 'Times New Roman'
    job_details_style.font.size = Pt(10)
    job_details_style.font.italic = True
    job_details_style.paragraph_format.space_after = Pt(4)

    # Body text style
    body_style = styles.add_style('ResumeBody', WD_STYLE_TYPE.PARAGRAPH)
    body_style.font.name = 'Times New Roman'
    body_style.font.size = Pt(10)
    body_style.paragraph_format.space_after = Pt(2)
    body_style.paragraph_format.left_indent = Inches(0.15)

    # Summary style
    summary_style = styles.add_style('Summary', WD_STYLE_TYPE.PARAGRAPH)
    summary_style.font.name = 'Times New Roman'
    summary_style.font.size = Pt(10)
    summary_style.paragraph_format.space_after = Pt(6)

    def add_section_divider():
        """Add a horizontal line as section divider."""
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(0)
        # Add a border line using paragraph border
        from docx.oxml.ns import nsdecls
        from docx.oxml import parse_xml
        p._p.append(parse_xml(
            f'<w:pPr {nsdecls("w")}>'
            '<w:pBdr>'
            '<w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/>'
            '</w:pBdr>'
            '</w:pPr>'
        ))

    # Contact section
    contact = data.get('contact', {})
    if contact.get('name'):
        doc.add_paragraph(contact['name'], style='ResumeName')

    contact_parts = []
    if contact.get('email'):
        contact_parts.append(contact['email'])
    if contact.get('phone'):
        contact_parts.append(contact['phone'])
    if contact.get('location'):
        contact_parts.append(contact['location'])

    if contact_parts:
        doc.add_paragraph(' | '.join(contact_parts), style='ContactInfo')

    links = []
    if contact.get('linkedin'):
        links.append(contact['linkedin'])
    if contact.get('github'):
        links.append(contact['github'])

    if links:
        doc.add_paragraph(' | '.join(links), style='ContactInfo')

    # Summary section
    if data.get('summary'):
        add_section_divider()
        doc.add_paragraph('SUMMARY', style='SectionHeader')
        summary_text = data['summary'].strip().replace('\n', ' ')
        doc.add_paragraph(summary_text, style='Summary')

    # Experience section
    if data.get('experience'):
        add_section_divider()
        doc.add_paragraph('EXPERIENCE', style='SectionHeader')

        for job in data['experience']:
            title_company = f"{job.get('title', '')} - {job.get('company', '')}"
            doc.add_paragraph(title_company, style='JobTitle')

            details = []
            if job.get('location'):
                details.append(job['location'])
            if job.get('dates'):
                details.append(job['dates'])

            if details:
                doc.add_paragraph(' | '.join(details), style='JobDetails')

            for highlight in job.get('highlights', []):
                doc.add_paragraph(f"• {highlight}", style='ResumeBody')

    # Education section
    if data.get('education'):
        add_section_divider()
        doc.add_paragraph('EDUCATION', style='SectionHeader')

        for edu in data['education']:
            doc.add_paragraph(edu.get('degree', ''), style='JobTitle')

            details = []
            if edu.get('school'):
                details.append(edu['school'])
            if edu.get('location'):
                details.append(edu['location'])
            if edu.get('dates'):
                details.append(edu['dates'])

            if details:
                doc.add_paragraph(' | '.join(details), style='JobDetails')

            if edu.get('gpa'):
                doc.add_paragraph(f"GPA: {edu['gpa']}", style='ResumeBody')

            for highlight in edu.get('highlights', []):
                doc.add_paragraph(f"• {highlight}", style='ResumeBody')

    # Skills section
    if data.get('skills'):
        add_section_divider()
        doc.add_paragraph('SKILLS', style='SectionHeader')

        for skill_group in data['skills']:
            category = skill_group.get('category', '')
            items = ', '.join(skill_group.get('items', []))
            p = doc.add_paragraph(style='ResumeBody')
            run = p.add_run(f"{category}: ")
            run.bold = True
            p.add_run(items)

    # Projects section
    if data.get('projects'):
        add_section_divider()
        doc.add_paragraph('PROJECTS', style='SectionHeader')

        for project in data['projects']:
            p = doc.add_paragraph(style='ResumeBody')
            run = p.add_run(project.get('name', ''))
            run.bold = True
            if project.get('link'):
                p.add_run(f" ({project['link']})")

            if project.get('description'):
                doc.add_paragraph(project['description'], style='ResumeBody')

    # Certifications section
    if data.get('certifications'):
        add_section_divider()
        doc.add_paragraph('CERTIFICATIONS', style='SectionHeader')

        for cert in data['certifications']:
            p = doc.add_paragraph(style='ResumeBody')
            run = p.add_run(cert.get('name', ''))
            run.bold = True
            if cert.get('issuer'):
                p.add_run(f" - {cert['issuer']}")
            if cert.get('date'):
                p.add_run(f" ({cert['date']})")

    doc.save(output_path)
