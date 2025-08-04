#!/usr/bin/env python3
"""
PDF Conversion Script for Proposal Documents

This script converts all markdown files in the proposal_documents folder to PDF format
with a maximum font size of 14 points and saves them to a Final Documents subfolder.

Requirements:
- markdown2: pip install markdown2
- weasyprint: pip install weasyprint
- pathlib (built-in)
- os (built-in)

Usage:
    python convert_proposals_to_pdf.py
"""

import os
import sys
from pathlib import Path
import markdown2
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

def create_custom_css():
    """
    Create CSS with maximum 14pt font sizes for all elements.
    """
    css_content = """
    @page {
        size: letter;
        margin: 1in;
    }

    /* Universal font family - ensure everything uses Times New Roman */
    * {
        font-family: 'Times New Roman', serif !important;
    }

    body {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        line-height: 1.6;
        color: #333;
        max-width: 100%;
    }
    
    /* Headers - all limited to 14pt max and Times New Roman */
    h1 {
        font-family: 'Times New Roman', serif;
        font-size: 14pt;
        font-weight: bold;
        text-decoration: underline;
        margin-top: 24pt;
        margin-bottom: 12pt;
        page-break-after: avoid;
    }

    h2 {
        font-family: 'Times New Roman', serif;
        font-size: 14pt;
        font-weight: bold;
        margin-top: 20pt;
        margin-bottom: 10pt;
        page-break-after: avoid;
    }

    h3 {
        font-family: 'Times New Roman', serif;
        font-size: 13pt;
        font-weight: bold;
        margin-top: 16pt;
        margin-bottom: 8pt;
        page-break-after: avoid;
    }

    h4 {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        font-weight: bold;
        margin-top: 14pt;
        margin-bottom: 6pt;
        page-break-after: avoid;
    }

    h5, h6 {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        font-weight: bold;
        margin-top: 12pt;
        margin-bottom: 4pt;
        page-break-after: avoid;
    }
    
    /* Paragraphs and text */
    p {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        margin-bottom: 12pt;
        text-align: justify;
    }

    /* Lists */
    ul, ol {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        margin-bottom: 12pt;
        padding-left: 20pt;
    }

    li {
        font-family: 'Times New Roman', serif;
        margin-bottom: 6pt;
    }

    /* Tables */
    table {
        font-family: 'Times New Roman', serif;
        font-size: 11pt;
        border-collapse: collapse;
        width: 100%;
        margin-bottom: 12pt;
    }

    th, td {
        font-family: 'Times New Roman', serif;
        border: 1pt solid #ccc;
        padding: 6pt;
        text-align: left;
    }

    th {
        font-family: 'Times New Roman', serif;
        background-color: #f5f5f5;
        font-weight: bold;
    }
    
    /* Code blocks - also use Times New Roman */
    pre, code {
        font-family: 'Times New Roman', serif;
        font-size: 10pt;
        background-color: #f8f8f8;
        border: 1pt solid #ddd;
        padding: 6pt;
        margin-bottom: 12pt;
    }
    
    code {
        padding: 2pt 4pt;
        display: inline;
    }
    
    /* Blockquotes */
    blockquote {
        font-family: 'Times New Roman', serif;
        font-size: 12pt;
        margin: 12pt 20pt;
        padding-left: 12pt;
        border-left: 3pt solid #ccc;
        font-style: italic;
    }

    /* Horizontal rules */
    hr {
        border: none;
        border-top: 1pt solid #ccc;
        margin: 20pt 0;
    }

    /* Links */
    a {
        font-family: 'Times New Roman', serif;
        color: #0066cc;
        text-decoration: underline;
    }

    /* Strong and emphasis */
    strong, b {
        font-family: 'Times New Roman', serif;
        font-weight: bold;
    }

    em, i {
        font-family: 'Times New Roman', serif;
        font-style: italic;
    }
    
    /* Page breaks */
    .page-break {
        page-break-before: always;
    }
    
    /* Avoid orphans and widows */
    p, li, h1, h2, h3, h4, h5, h6 {
        orphans: 2;
        widows: 2;
    }
    """
    return css_content

def convert_markdown_to_pdf(md_file_path, output_dir):
    """
    Convert a single markdown file to PDF with custom styling.
    
    Args:
        md_file_path (Path): Path to the markdown file
        output_dir (Path): Directory to save the PDF
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Read the markdown file
        with open(md_file_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown2.markdown(
            markdown_content,
            extras=[
                'fenced-code-blocks',
                'tables',
                'header-ids',
                'toc',
                'strike',
                'task_list'
            ]
        )
        
        # Wrap in basic HTML structure
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>{md_file_path.stem}</title>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """
        
        # Create CSS
        css = CSS(string=create_custom_css())
        
        # Generate PDF filename
        pdf_filename = md_file_path.stem + '.pdf'
        pdf_path = output_dir / pdf_filename
        
        # Convert to PDF
        font_config = FontConfiguration()
        html_doc = HTML(string=full_html)
        html_doc.write_pdf(pdf_path, stylesheets=[css], font_config=font_config)
        
        print(f"✓ Successfully converted: {md_file_path.name} → {pdf_filename}")
        return True
        
    except Exception as e:
        print(f"✗ Error converting {md_file_path.name}: {str(e)}")
        return False

def main():
    """
    Main function to process all markdown files in proposal_documents folder.
    """
    # Define paths
    script_dir = Path(__file__).parent
    proposal_docs_dir = script_dir / 'proposal_documents'
    final_docs_dir = script_dir / 'Final Documents'
    
    # Check if proposal_documents directory exists
    if not proposal_docs_dir.exists():
        print(f"Error: {proposal_docs_dir} directory not found!")
        sys.exit(1)
    
    # Create Final Documents directory if it doesn't exist
    final_docs_dir.mkdir(exist_ok=True)
    print(f"Output directory: {final_docs_dir}")
    
    # Find all markdown files
    md_files = list(proposal_docs_dir.glob('*.md'))
    
    if not md_files:
        print("No markdown files found in proposal_documents directory!")
        sys.exit(1)
    
    print(f"Found {len(md_files)} markdown files to convert:")
    for md_file in md_files:
        print(f"  - {md_file.name}")
    
    print("\nStarting conversion process...")
    
    # Convert each file
    successful_conversions = 0
    failed_conversions = 0
    
    for md_file in md_files:
        if convert_markdown_to_pdf(md_file, final_docs_dir):
            successful_conversions += 1
        else:
            failed_conversions += 1
    
    # Summary
    print(f"\nConversion Summary:")
    print(f"  ✓ Successful: {successful_conversions}")
    print(f"  ✗ Failed: {failed_conversions}")
    print(f"  📁 Output directory: {final_docs_dir}")
    
    if failed_conversions > 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
