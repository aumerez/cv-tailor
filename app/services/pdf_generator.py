from pathlib import Path

import markdown
import weasyprint

CSS = """
@page {
    size: A4;
    margin: 1.5cm 2cm;
}
body {
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.4;
    color: #222;
}
h1 {
    font-size: 20pt;
    margin-bottom: 2pt;
    color: #1a1a1a;
    border-bottom: 2px solid #2563eb;
    padding-bottom: 4pt;
}
h2 {
    font-size: 13pt;
    color: #2563eb;
    margin-top: 14pt;
    margin-bottom: 4pt;
    text-transform: uppercase;
    letter-spacing: 0.5pt;
}
h3 {
    font-size: 11pt;
    margin-top: 8pt;
    margin-bottom: 2pt;
}
p {
    margin: 2pt 0;
}
ul {
    margin: 2pt 0;
    padding-left: 16pt;
}
li {
    margin-bottom: 2pt;
}
strong {
    color: #1a1a1a;
}
a {
    color: #2563eb;
    text-decoration: none;
}
"""


def markdown_to_html(md_text: str) -> str:
    html_body = markdown.markdown(md_text, extensions=["tables", "smarty"])
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{html_body}</body></html>"""


def generate_pdf(md_text: str, output_path: Path) -> Path:
    html = markdown_to_html(md_text)
    weasyprint.HTML(string=html).write_pdf(str(output_path))
    return output_path
