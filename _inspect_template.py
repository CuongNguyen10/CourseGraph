import sys
import zipfile
import xml.etree.ElementTree as ET

path = sys.argv[1]
with zipfile.ZipFile(path) as z:
    ns = {
        "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
        "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    }
    root = ET.fromstring(z.read("ppt/presentation.xml"))
    size = root.find("p:sldSz", ns)
    print("SIZE", size.attrib if size is not None else None)
    names = [n for n in z.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml")]
    names.sort(key=lambda n: int(n.rsplit("slide", 1)[1].split(".")[0]))
    for name in names:
        slide = ET.fromstring(z.read(name))
        texts = [node.text or "" for node in slide.findall(".//a:t", ns)]
        print(f"\n{name}\n" + " | ".join(text for text in texts if text.strip()))
