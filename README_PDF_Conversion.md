# PDF Conversion Script for Proposal Documents

This script converts all markdown files in the `proposal_documents` folder to PDF format with specific formatting requirements and saves them to a `Final Documents` subfolder.

## Features

- **Font Consistency**: All text uses Times New Roman font
- **Font Size Limit**: Maximum font size of 14 points (even for headers)
- **Professional Formatting**: Letter-size pages with 1-inch margins
- **Automatic Processing**: Converts all `.md` files in the proposal_documents folder
- **Organized Output**: Creates a "Final Documents" subfolder for all PDFs

## Requirements

- Python 3.x
- Required Python packages:
  - `markdown2` (for markdown to HTML conversion)
  - `weasyprint` (for HTML to PDF conversion)

## Installation

### Option 1: Automatic Setup
Run the setup script to install dependencies and convert files:
```bash
./setup_and_run.sh
```

### Option 2: Manual Installation
1. Install required packages:
```bash
pip3 install -r requirements.txt
```

2. Run the conversion script:
```bash
python3 convert_proposals_to_pdf.py
```

## Usage

1. Ensure your markdown files are in the `proposal_documents` folder
2. Run the conversion script using one of the methods above
3. Find your PDFs in the newly created `Final Documents` folder

## Output

The script will:
- Create a `Final Documents` subfolder if it doesn't exist
- Convert each `.md` file to a corresponding `.pdf` file
- Display progress and summary information
- Report any conversion errors

## Font and Formatting Specifications

- **Font Family**: Times New Roman for all text elements
- **Maximum Font Size**: 14 points (applied to all headers)
- **Body Text**: 12 points
- **H1 Headers**: 14 points, bold, and underlined
- **Page Size**: Letter (8.5" x 11")
- **Margins**: 1 inch on all sides
- **Line Height**: 1.6 for better readability

## File Structure

```
project_root/
├── proposal_documents/          # Input markdown files
│   ├── Proposal_Executive_Summary.md
│   ├── Proposal_Technical_Approach.md
│   └── ... (other proposal files)
├── Final Documents/             # Output PDF files (created by script)
│   ├── Proposal_Executive_Summary.pdf
│   ├── Proposal_Technical_Approach.pdf
│   └── ... (converted PDFs)
├── convert_proposals_to_pdf.py  # Main conversion script
├── requirements.txt             # Python dependencies
├── setup_and_run.sh            # Automated setup and run script
└── README_PDF_Conversion.md     # This documentation
```

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Install required packages using `pip3 install -r requirements.txt`
2. **Permission Errors**: Ensure you have write permissions in the project directory
3. **Font Issues**: The script uses Times New Roman which should be available on most systems

### Error Messages

- If conversion fails for a specific file, the script will continue with other files
- Check the console output for specific error messages
- Ensure markdown files are properly formatted

## Customization

To modify formatting, edit the `create_custom_css()` function in `convert_proposals_to_pdf.py`:
- Change font sizes by modifying the `font-size` properties
- Adjust margins by changing the `@page` margin settings
- Modify spacing by adjusting `margin-top` and `margin-bottom` values

## Support

For issues or questions about the conversion script, check:
1. Console output for specific error messages
2. Ensure all dependencies are properly installed
3. Verify input files are valid markdown format
