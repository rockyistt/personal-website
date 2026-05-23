#!/usr/bin/env python3
"""Fix the index.py file by removing duplicate data_pipeline content"""

with open('api/index.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and remove the duplicate lines
output = []
skip_until_education = False
for i, line in enumerate(lines):
    # Check if we're at the end of PROJECTS (the closing }])
    if i > 450 and line.strip() == '}' and output and output[-1].strip() == ']':
        output.append(line)
        skip_until_education = True
        continue
    
    # Skip lines until we find EDUCATION
    if skip_until_education:
        if line.strip().startswith('EDUCATION = {'):
            skip_until_education = False
            output.append(line)
        continue
    
    output.append(line)

with open('api/index.py', 'w', encoding='utf-8') as f:
    f.writelines(output)

print("Fixed index.py successfully")
