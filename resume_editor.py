#!/usr/bin/env python3
"""Resume Editor CLI - Generate professional resumes from YAML files."""

import argparse
import sys
from pathlib import Path

import yaml

from generators.pdf_generator import generate_pdf
from generators.docx_generator import generate_docx


def load_yaml(file_path: str) -> dict:
    """Load and parse a YAML file."""
    path = Path(file_path)
    if not path.exists():
        print(f"Error: Input file not found: {file_path}")
        sys.exit(1)

    try:
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except yaml.YAMLError as e:
        print(f"Error parsing YAML file: {e}")
        sys.exit(1)


def detect_format(output_path: str) -> str:
    """Detect output format from file extension."""
    ext = Path(output_path).suffix.lower()
    if ext == '.pdf':
        return 'pdf'
    elif ext in ('.docx', '.doc'):
        return 'docx'
    else:
        return None


def main():
    parser = argparse.ArgumentParser(
        description='Generate professional resumes from YAML files.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s resume.yaml -o output.pdf
  %(prog)s resume.yaml -o output.docx
  %(prog)s resume.yaml -o /path/to/resume.pdf -f pdf
        '''
    )

    parser.add_argument(
        'input',
        help='Path to the YAML input file'
    )

    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output file path (e.g., resume.pdf or resume.docx)'
    )

    parser.add_argument(
        '-f', '--format',
        choices=['pdf', 'docx'],
        help='Output format (auto-detected from extension if not specified)'
    )

    args = parser.parse_args()

    # Determine output format
    output_format = args.format or detect_format(args.output)
    if not output_format:
        print("Error: Could not determine output format. Use -f to specify 'pdf' or 'docx'.")
        sys.exit(1)

    # Load resume data
    print(f"Loading resume data from: {args.input}")
    data = load_yaml(args.input)

    # Ensure output directory exists
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Generate resume
    print(f"Generating {output_format.upper()} resume...")
    try:
        if output_format == 'pdf':
            generate_pdf(data, str(output_path))
        else:
            generate_docx(data, str(output_path))

        print(f"Resume saved to: {output_path.absolute()}")
    except Exception as e:
        print(f"Error generating resume: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
