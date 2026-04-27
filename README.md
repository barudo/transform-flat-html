# Transform Flat HTML Structure into Nested HTML Structure

**Upwork Task Id:** 32553236

## Job Title
Write a script to transform flat HTML structure into nested HTML structure

## Overview
This project provides a script that converts a flat HTML document with heading hierarchy (h1, h2, h3, etc.) into a properly nested HTML structure with semantic `<section>` elements.

## Problem Statement
HTML documents often contain heading tags (h1, h2, h3, etc.) that define a document's hierarchy, but the content between these headings remains flat. This makes it difficult to programmatically work with logical sections of the document.

## Solution
This script transforms flat HTML structures by:
- Reading a custom HTML file
- Analyzing the heading hierarchy (h1, h2, h3, etc.)
- Creating nested `<section>` elements based on heading levels
- Assigning class attributes to indicate nesting level (e.g., `class="level-1"` for h1 sections)
- Placing content between headings into the corresponding section
- Writing the modified HTML file

## Critical Requirements

✓ **Delivers a script** in Python, JavaScript or TypeScript  
✓ **Reads an input HTML file** and transforms flat h1/h2/h3 structure into nested elements  
✓ **Includes class attributes** indicating the level (e.g., `class="level-1"` for h1)  
✓ **Places content** between headings within the corresponding section elements  

## Example Transformation

### Input (Flat Structure)
```html
<html>
<body>
  <h1>Chapter 1</h1>
  <p>Introduction content...</p>
  
  <h2>Section 1.1</h2>
  <p>Section content...</p>
  
  <h2>Section 1.2</h2>
  <p>Another section...</p>
  
  <h3>Subsection 1.2.1</h3>
  <p>Subsection content...</p>
</body>
</html>
```

### Output (Nested Structure)
```html
<html>
<body>
  <section class="level-1">
    <h1>Chapter 1</h1>
    <p>Introduction content...</p>
    
    <section class="level-2">
      <h2>Section 1.1</h2>
      <p>Section content...</p>
    </section>
    
    <section class="level-2">
      <h2>Section 1.2</h2>
      <p>Another section...</p>
      
      <section class="level-3">
        <h3>Subsection 1.2.1</h3>
        <p>Subsection content...</p>
      </section>
    </section>
  </section>
</body>
</html>
```

## How It Works

1. **Parse Input**: Reads the HTML file and parses its structure
2. **Identify Headings**: Locates all heading tags (h1-h6) and their nesting levels
3. **Build Structure**: Creates nested `<section>` elements based on heading hierarchy
4. **Preserve Content**: Maintains all content between headings within appropriate sections
5. **Add Metadata**: Assigns class attributes like `level-1`, `level-2`, etc. to sections
6. **Write Output**: Saves the transformed HTML to a new file

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Quick Start

1. **Create virtual environment** (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the transformation**:
```bash
python3 transform_html.py input.html output.html
```

## Usage

```bash
# Basic usage
python3 transform_html.py input.html output.html

# If output file is not specified, defaults to output.html
python3 transform_html.py input.html
```

### Command Line Arguments
- `input_file` (required): Path to the input HTML file
- `output_file` (optional): Path to save the transformed HTML. Defaults to `output.html`

## Implementation Languages

This script can be implemented in:
- **Python** (recommended for simplicity)
- **JavaScript** (for browser/Node.js environments)
- **TypeScript** (for type safety)
- Other languages available upon discussion

## Key Features

- ✅ Preserves all original HTML content
- ✅ Maintains proper nesting hierarchy
- ✅ Adds semantic `<section>` elements
- ✅ Assigns level-based class attributes
- ✅ Handles multiple levels of nesting (h1-h6)
- ✅ Processes any HTML file format

## Implementation Status

✅ **COMPLETED** - Python implementation with all critical requirements met

### What Was Implemented

- **Language**: Python 3 with BeautifulSoup4 for HTML parsing
- **Features**:
  - Reads custom HTML files with heading hierarchy
  - Transforms flat h1/h2/h3 structure into properly nested sections
  - Assigns `class="level-X"` attributes to all sections
  - Preserves all content between headings
  - Handles multiple nesting levels (h1-h6)
  - Writes transformed HTML to output file

### How It Works

1. Parses the input HTML file using BeautifulSoup
2. Iterates through elements, identifying headings
3. When a heading is found, creates a `<section>` element with appropriate level class
4. Recursively nests subsections based on heading hierarchy
5. Places all content between headings into the corresponding section
6. Outputs the transformed HTML

## File Structure

```
transform-flat-html/
├── README.md                 # This file
├── transform_html.py         # Main transformation script
├── requirements.txt          # Python dependencies (beautifulsoup4)
├── venv/                     # Virtual environment (after installation)
├── input.html               # Example input file
├── output.html              # Example output file (generated)
└── attachments/
    └── Bildschirmfoto...    # Original requirement screenshot
```

## Technical Considerations

- The script respects the original heading hierarchy
- Deeper heading levels automatically nest within higher levels
- Content before the first heading remains at the document root level
- Self-closing tags and special HTML elements are preserved
- The script handles edge cases like missing heading levels

## Contributing

When contributing or implementing this script, ensure:
1. All heading levels are properly nested
2. No content is lost during transformation
3. Output HTML is valid and well-formed
4. Class attributes follow the `level-X` naming convention
5. Test cases cover various nesting scenarios

## License

[Add license information if applicable]

---

For questions or clarifications about the requirements, please refer to the critical criteria listed above.
