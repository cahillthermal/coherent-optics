# pip install markitdown[pdf]
# pip install "markitdown[docx]"

from pathlib import Path
from markitdown import MarkItDown

# List your files here (mix of .pdf and .docx is fine)
files = [
    "sun_FDPBD_rsi23.pdf",
]

md = MarkItDown()

for file_name in files:
    input_path = Path(file_name)
    if not input_path.exists():
        print(f"File not found: {input_path}")
        continue

    output_path = input_path.with_suffix(".md")
    print(f"Converting {input_path} -> {output_path}...")
    result = md.convert(input_path)
    output_path.write_text(result.text_content, encoding="utf-8")
    print(f"Saved {output_path}")
