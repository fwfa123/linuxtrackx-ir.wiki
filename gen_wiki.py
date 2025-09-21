import xml.etree.ElementTree as ET
import os
import os.path as op
import shutil
WIKI_DIR = "/media/mario/Local_Git/git-repos/linuxtrackx-ir.wiki"
QHP = "/media/mario/Local_Git/git-repos/linuxtrackx-ir/src/qt_gui/ltr_gui.qhp"
root = ET.parse(QHP).getroot()
sections = root.findall(".//toc/section/section")
order = []
for s in sections:
    title = s.get("title")
    ref = s.get("ref") or ""
    base = op.splitext(op.basename(ref))[0]
    if base:
        order.append((title, base))
with open(op.join(WIKI_DIR, "_Sidebar.md"), "w", encoding="utf-8") as f:
    f.write("# Linuxtrack X-IR\n\n")
    f.write("- [[Home]]\n")
    for title, base in order:
        f.write(f"- [[{title}|{base}]]\n")
src = op.join(WIKI_DIR, "dev_setup.md")
dst = op.join(WIKI_DIR, "Home.md")
if op.exists(src):
    shutil.copyfile(src, dst)
print("Generated _Sidebar.md and Home.md")
