"""
PDF to Markdown Converter using markitdown
Converts resume PDFs to markdown for website content
"""

import sys
import markitdown
from pathlib import Path

def convert_pdf_to_markdown(pdf_path, output_path):
    """Convert PDF to Markdown using markitdown"""
    print(f"🔄 Converting: {pdf_path}")
    
    try:
        # Load and convert PDF
        converter = markitdown.MarkItDown()
        result = converter.convert(pdf_path)
        
        # Save to markdown file
        Path(output_path).write_text(result.text_content, encoding='utf-8')
        print(f"✅ Saved to: {output_path}")
        print(f"   Size: {len(result.text_content)} characters\n")
        
        return result.text_content
    except Exception as e:
        print(f"❌ Error: {e}\n")
        return None

if __name__ == "__main__":
    # Define file paths
    chinese_pdf = r"C:\UT Journey\BusinessDay\毕业求职\简历_董鲁祺.pdf"
    english_pdf = r"C:\UT Journey\BusinessDay\General materia\LuqiDong_CV_LLM&Data.pdf"
    
    output_dir = r"C:\UT Journey\Projects for VScode\personal-website"
    
    print("=" * 60)
    print("📄 PDF to Markdown Conversion")
    print("=" * 60 + "\n")
    
    # Convert Chinese resume
    print("🇨🇳 Converting Chinese Resume...")
    chinese_md = convert_pdf_to_markdown(
        chinese_pdf,
        Path(output_dir) / "resume_zh.md"
    )
    
    # Convert English CV
    print("🇬🇧 Converting English CV...")
    english_md = convert_pdf_to_markdown(
        english_pdf,
        Path(output_dir) / "resume_en.md"
    )
    
    print("=" * 60)
    print("✅ Conversion Complete!")
    print("=" * 60)
