# Markdown Resume Generator

A simple Python script to convert Markdown-formatted resumes into HTML and PDF formats with custom styling.

## Features

- Converts Markdown to HTML with custom CSS styling
- Generates PDF versions from the styled HTML
- Easy to use command-line interface
- Supports standard Markdown syntax

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/harmenx/resume-generator.git
   cd resume-generator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script with your Markdown resume file as an argument:

```bash
python generate_resume.py resume.md
```

This will generate:
- `resume.html` - Styled HTML version
- `resume.pdf` - PDF version

## Dependencies

- `markdown-it-py` - For Markdown parsing
- `weasyprint` - For PDF generation

## Example

Given a `resume.md` file with your resume content in Markdown format, running the script will produce styled HTML and PDF outputs ready for distribution.

## Customization

- Edit `style.css` to customize the appearance of your resume
- Modify the Markdown content in your input file as needed

## License

This project is open source. Feel free to use and modify as needed.
