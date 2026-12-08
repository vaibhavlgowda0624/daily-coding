from pathlib import Path

file = Path("document.pdf")

if file.exists():
    header = file.read_bytes()[:8]

    if file.suffix.lower() == ".pdf" and header.startswith(b"%PDF-"):
        print("PDF signature detected")
    else:
        print("Extension and file signature may not match")
else:
    print("File not found")
