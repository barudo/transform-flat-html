#!/usr/bin/env python3
"""
Transform flat HTML structure into nested HTML structure.

This script converts HTML documents with heading hierarchy (h1, h2, h3, etc.)
into properly nested HTML structure with semantic <section> elements.

Each section includes a class attribute indicating the level (e.g., class="level-1").
"""

import sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag


def get_heading_level(tag_name: str) -> int:
    """Extract heading level from tag name (h1 -> 1, h2 -> 2, etc.)."""
    if tag_name.startswith('h') and tag_name[1:].isdigit():
        return int(tag_name[1])
    return None


def transform_html(html_content: str) -> str:
    """
    Transform flat HTML structure into nested sections.
    
    Args:
        html_content: The HTML content as a string
        
    Returns:
        Transformed HTML content with nested sections
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Find the body tag, or use the entire soup if no body exists
    body = soup.find('body')
    if body is None:
        body = soup
    
    # Get all children
    children = list(body.children)
    
    # Process and build nested structure
    processed = []
    i = 0
    while i < len(children):
        child = children[i]
        if is_heading(child):
            level = get_heading_level(child.name)
            section, next_i = build_section(children, i, level, 0)
            processed.append(section)
            i = next_i
        elif isinstance(child, NavigableString):
            text = str(child).strip()
            if text:
                processed.append(child.extract())
            else:
                child.extract()
            i += 1
        else:
            processed.append(child.extract())
            i += 1
    
    # Clear and rebuild
    body.clear()
    for item in processed:
        body.append(item)
    
    return str(soup)


def is_heading(element) -> bool:
    """Check if element is a heading tag."""
    return isinstance(element, Tag) and element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']


def build_section(elements: list, start_index: int, level: int, parent_level: int) -> tuple:
    """
    Build a section from a heading and collect content until next heading at same level.
    
    Returns:
        Tuple of (section_element, next_index_to_process)
    """
    heading = elements[start_index]
    section = Tag(name='section')
    section['class'] = [f'level-{level}']
    section.append(heading.extract())
    
    i = start_index + 1
    while i < len(elements):
        element = elements[i]
        
        if is_heading(element):
            next_level = get_heading_level(element.name)
            
            # If same level or higher level (lower number), stop
            if next_level <= level:
                return section, i
            
            # If deeper level, recursively build subsection
            if next_level > level:
                subsection, i = build_section(elements, i, next_level, level)
                section.append(subsection)
                continue
        
        # Add other content
        if isinstance(element, NavigableString):
            text = str(element).strip()
            if text:
                section.append(element.extract())
            else:
                element.extract()
        else:
            section.append(element.extract())
        
        i += 1
    
    return section, i



def main():
    """Main entry point for the script."""
    if len(sys.argv) < 2:
        print("Usage: python transform_html.py <input_file> [output_file]")
        print("\nIf output_file is not specified, it will be written as output.html")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "output.html"
    
    # Read input file
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    # Transform HTML
    try:
        transformed_html = transform_html(html_content)
    except Exception as e:
        print(f"Error transforming HTML: {e}")
        sys.exit(1)
    
    # Write output file
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(transformed_html)
        print(f"✓ Successfully transformed HTML")
        print(f"  Input:  {input_file}")
        print(f"  Output: {output_file}")
    except Exception as e:
        print(f"Error writing output file: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
