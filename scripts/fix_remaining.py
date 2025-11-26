import re

# Read the file
with open('scripts/download_missing_species_images.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Fix the lines
fixed_lines = []
for line in lines:
    # Fix lines starting with "- " (with space)
    if line.strip().startswith('- '):
        species = line.strip()[2:]  # Remove "- "
        fixed_lines.append(f'    "{species}",\n')
    # Fix lines starting with "-" (without space)
    elif line.strip().startswith('-'):
        species = line.strip()[1:]  # Remove "-"
        fixed_lines.append(f'    "{species}",\n')
    else:
        fixed_lines.append(line)

# Write back
with open('scripts/download_missing_species_images.py', 'w', encoding='utf-8') as f:
    f.writelines(fixed_lines)

print("Fixed all malformed entries") 