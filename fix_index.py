#!/usr/bin/env python3
"""Fix the index.py file by removing duplicate lines after PROJECTS"""

import re

with open('api/index.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "]}" that closes PROJECTS
output_lines = []
found_projects_end = False
skip_mode = False

for i, line in enumerate(lines):
    if not found_projects_end:
        output_lines.append(line)
        # Look for the PROJECTS closing pattern
        if line.strip() == '}' and i > 300 and ''.join(lines[i-5:i+1]).count(']') > 0:
            # Check if next line starts with garbage (not EDUCATION)
            if i + 1 < len(lines) and not lines[i+1].strip().startswith('EDUCATION'):
                found_projects_end = True
                skip_mode = True
    else:
        # Skip lines until we find EDUCATION
        if line.strip().startswith('EDUCATION = {'):
            skip_mode = False
            found_projects_end = False
        if not skip_mode:
            output_lines.append(line)

with open('api/index.py', 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print("Fixed successfully")
