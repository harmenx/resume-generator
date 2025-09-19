import sys
from markdown_it import MarkdownIt
from weasyprint import HTML

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_resume.py <input_markdown_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_html = input_file.replace(".md", ".html")
    output_pdf = input_file.replace(".md", ".pdf")

    with open(input_file, "r") as f:
        md_content = f.read()

    with open("style.css", "r") as f:
        css_content = f.read()

    md = MarkdownIt()
    html_content = md.render(md_content)

    html_with_style = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Resume</title>
        <style>{css_content}</style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    with open(output_html, "w") as f:
        f.write(html_with_style)

    HTML(string=html_with_style).write_pdf(output_pdf)

    print(f"Successfully generated {output_html} and {output_pdf}")

if __name__ == "__main__":
    main()