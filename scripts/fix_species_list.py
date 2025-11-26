import re

# Read the original file
with open('scripts/download_missing_species_images.py', 'r') as f:
    content = f.read()

# Fix the malformed entries
# Replace lines starting with "- " with proper Python string format
content = re.sub(r'^- ([A-Z][a-zA-Z_]+)', r'    "\1",', content, flags=re.MULTILINE)

# Fix the unquoted entry
content = re.sub(r'^\s+([A-Z][a-zA-Z_]+)$', r'    "\1",', content, flags=re.MULTILINE)

# Write the fixed content back
with open('scripts/download_missing_species_images.py', 'w') as f:
    f.write(content)

print("Fixed species list formatting") 