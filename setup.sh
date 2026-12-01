#!/bin/bash
# Pasang kode ke /home/claude/work (path ini ditanam di kode). Jalankan dari akar repo.
set -e
mkdir -p /home/claude/work/batch/aud
cp -r work/* /home/claude/work/
python3 -c "import cairo, numpy" 2>/dev/null || pip install --break-system-packages pycairo numpy
fc-list | grep -qi poppins || echo "PERINGATAN: font Poppins tidak ada"
echo "siap: cd /home/claude/work/batch && python3 gen.py render <nama> && python3 gen.py mix <nama>"
