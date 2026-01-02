# Resume Editor CLI

A Python CLI tool that generates professional PDF and DOCX resumes from YAML files.

## Features

- Generate resumes in **PDF** or **DOCX** format
- Clean, professional styling (no colors, easy to read)
- Template-based approach with consistent formatting
- Supports multiple sections: Contact, Summary, Experience, Education, Skills, Projects, Certifications

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/resume-editor.git
cd resume-editor

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Generate PDF
python resume_editor.py resume.yaml -o output.pdf

# Generate DOCX
python resume_editor.py resume.yaml -o output.docx

# Specify output path
python resume_editor.py resume.yaml -o /path/to/my_resume.pdf

# Explicitly set format
python resume_editor.py resume.yaml -o resume -f pdf
```

## Input Format

Create a YAML file with your resume data. See `sample_resume.yaml` for a complete example.

```yaml
contact:
  name: "Your Name"
  email: "your.email@example.com"
  phone: "+1-555-123-4567"
  location: "City, State"
  linkedin: "linkedin.com/in/yourprofile"  # optional
  github: "github.com/yourusername"         # optional

summary: |
  Brief professional summary describing your experience
  and career objectives.

skills:
  - category: "Languages"
    items: ["Python", "JavaScript", "Go"]
  - category: "Tools"
    items: ["Docker", "Kubernetes", "AWS"]

experience:
  - title: "Job Title"
    company: "Company Name"
    location: "City, State"
    dates: "2020 - Present"
    highlights:
      - "Achievement or responsibility"
      - "Another key accomplishment"

education:
  - degree: "Degree Name"
    school: "School Name"
    location: "City, State"
    dates: "2016 - 2020"
    gpa: "3.8/4.0"  # optional
    highlights:     # optional
      - "Relevant coursework or achievement"

projects:  # optional section
  - name: "Project Name"
    description: "Brief description of the project"
    link: "github.com/user/project"

certifications:  # optional section
  - name: "Certification Name"
    issuer: "Issuing Organization"
    date: "2023"
```

## Requirements

- Python 3.8+
- PyYAML
- ReportLab (for PDF generation)
- python-docx (for DOCX generation)

## License

MIT
