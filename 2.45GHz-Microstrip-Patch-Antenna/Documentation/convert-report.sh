#!/bin/bash

set -e

# Navigate to the script's directory
cd "$(dirname "$0")"

# Convert the Word document to Markdown
pandoc "2.45GHz Microstrip Patch Antenna Project.docx" \
    --from=docx \
    --to=gfm+tex_math_dollars \
    --extract-media=images \
    --wrap=none \
    --output=Design-Report.md

echo "Design report successfully converted."