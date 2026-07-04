#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path
import pymupdf4llm

def convert_pdf_to_md(pdf_path: Path, output_dir: Path):
    """Converts a single PDF to Markdown and saves it in the specified output directory."""
    if not pdf_path.exists():
        print(f"Error: File {pdf_path} not found.")
        return False
    
    md_file = output_dir / pdf_path.with_suffix(".md").name
    
    try:
        print(f"Converting: {pdf_path.name}...")
        image_dir = output_dir / "images"
        md_text = pymupdf4llm.to_markdown(str(pdf_path), write_images=True, image_path=str(image_dir))
        
        with open(md_file, "w", encoding="utf-8") as f:
            f.write(md_text)
        
        print(f"Success: {md_file}")
        return True
    except Exception as e:
        print(f"Failed to convert {pdf_path.name}: {e}")
        return False

def run_conversion(input_path: Path, output: Path = None, recursive: bool = False):
    """Core logic refactored for programmatic access by convert_4.py."""
    input_path = input_path.resolve()
    output_dir = output.resolve() if output else input_path.parent
    
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)

    if input_path.is_file():
        return convert_pdf_to_md(input_path, output_dir)
    elif input_path.is_dir():
        pdfs = list(input_path.rglob("*.pdf")) if recursive else [p for p in input_path.iterdir() if p.suffix.lower() == ".pdf"]
        
        if not pdfs:
            print("No PDF files found.")
            return True
        
        for pdf in pdfs:
            target_dir = output_dir / pdf.parent.relative_to(input_path) if recursive else output_dir
            target_dir.mkdir(parents=True, exist_ok=True)
            convert_pdf_to_md(pdf, target_dir)
        return True
    return False

def main():
    """Standalone CLI entry point for module_mupdf_2.py."""
    parser = argparse.ArgumentParser(description="muPDF-based PDF to Markdown converter.")
    parser.add_argument("input", type=Path, help="Input PDF file or folder.")
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument("-r", "--recursive", action="store_true")
    
    args = parser.parse_args()
    
    success = run_conversion(args.input, args.output, args.recursive)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()