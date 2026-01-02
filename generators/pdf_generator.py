"""PDF Resume Generator using ReportLab."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.colors import black


def generate_pdf(data: dict, output_path: str) -> None:
    """Generate a professional PDF resume from the provided data."""
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(ParagraphStyle(
        name='Name',
        parent=styles['Heading1'],
        fontSize=18,
        alignment=TA_CENTER,
        spaceAfter=2,
        fontName='Times-Bold',
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='ContactInfo',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_CENTER,
        spaceAfter=12,
        fontName='Times-Roman',
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='SectionHeader',
        parent=styles['Heading2'],
        fontSize=12,
        spaceBefore=12,
        spaceAfter=6,
        fontName='Times-Bold',
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='JobTitle',
        parent=styles['Normal'],
        fontSize=11,
        fontName='Times-Bold',
        spaceAfter=1,
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='JobDetails',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Times-Italic',
        spaceAfter=4,
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='ResumeBody',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Times-Roman',
        spaceAfter=3,
        leftIndent=12,
        textColor=black,
    ))

    styles.add(ParagraphStyle(
        name='Summary',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Times-Roman',
        spaceAfter=6,
        textColor=black,
    ))

    story = []

    # Contact section
    contact = data.get('contact', {})
    if contact.get('name'):
        story.append(Paragraph(contact['name'], styles['Name']))

    contact_parts = []
    if contact.get('email'):
        contact_parts.append(contact['email'])
    if contact.get('phone'):
        contact_parts.append(contact['phone'])
    if contact.get('location'):
        contact_parts.append(contact['location'])

    if contact_parts:
        story.append(Paragraph(' | '.join(contact_parts), styles['ContactInfo']))

    links = []
    if contact.get('linkedin'):
        links.append(contact['linkedin'])
    if contact.get('github'):
        links.append(contact['github'])

    if links:
        story.append(Paragraph(' | '.join(links), styles['ContactInfo']))

    # Summary section
    if data.get('summary'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('SUMMARY', styles['SectionHeader']))
        summary_text = data['summary'].strip().replace('\n', ' ')
        story.append(Paragraph(summary_text, styles['Summary']))

    # Experience section
    if data.get('experience'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('EXPERIENCE', styles['SectionHeader']))

        for job in data['experience']:
            title_company = f"{job.get('title', '')} - {job.get('company', '')}"
            story.append(Paragraph(title_company, styles['JobTitle']))

            details = []
            if job.get('location'):
                details.append(job['location'])
            if job.get('dates'):
                details.append(job['dates'])

            if details:
                story.append(Paragraph(' | '.join(details), styles['JobDetails']))

            for highlight in job.get('highlights', []):
                story.append(Paragraph(f"• {highlight}", styles['ResumeBody']))

            story.append(Spacer(1, 6))

    # Education section
    if data.get('education'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('EDUCATION', styles['SectionHeader']))

        for edu in data['education']:
            story.append(Paragraph(edu.get('degree', ''), styles['JobTitle']))

            details = []
            if edu.get('school'):
                details.append(edu['school'])
            if edu.get('location'):
                details.append(edu['location'])
            if edu.get('dates'):
                details.append(edu['dates'])

            if details:
                story.append(Paragraph(' | '.join(details), styles['JobDetails']))

            if edu.get('gpa'):
                story.append(Paragraph(f"GPA: {edu['gpa']}", styles['ResumeBody']))

            for highlight in edu.get('highlights', []):
                story.append(Paragraph(f"• {highlight}", styles['ResumeBody']))

            story.append(Spacer(1, 4))

    # Skills section
    if data.get('skills'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('SKILLS', styles['SectionHeader']))

        for skill_group in data['skills']:
            category = skill_group.get('category', '')
            items = ', '.join(skill_group.get('items', []))
            story.append(Paragraph(f"<b>{category}:</b> {items}", styles['ResumeBody']))

    # Projects section
    if data.get('projects'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('PROJECTS', styles['SectionHeader']))

        for project in data['projects']:
            name = project.get('name', '')
            link = project.get('link', '')
            title_text = f"<b>{name}</b>"
            if link:
                title_text += f" ({link})"
            story.append(Paragraph(title_text, styles['ResumeBody']))

            if project.get('description'):
                story.append(Paragraph(project['description'], styles['ResumeBody']))

            story.append(Spacer(1, 4))

    # Certifications section
    if data.get('certifications'):
        story.append(HRFlowable(width="100%", thickness=0.5, color=black))
        story.append(Paragraph('CERTIFICATIONS', styles['SectionHeader']))

        for cert in data['certifications']:
            cert_text = f"<b>{cert.get('name', '')}</b>"
            if cert.get('issuer'):
                cert_text += f" - {cert['issuer']}"
            if cert.get('date'):
                cert_text += f" ({cert['date']})"
            story.append(Paragraph(cert_text, styles['ResumeBody']))

    doc.build(story)
