"""Build the installable plugin using Python 3.10 or later."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

root = Path(__file__).resolve().parent
src = root / "src"
meta = ET.parse(src / "META-INF/plugin.xml")
providers = meta.find("extensions")
assert len(providers) == len({p.get("id") for p in providers}) == 10
resources = {"META-INF/plugin.xml", "META-INF/pluginIcon.svg", "META-INF/pluginIcon_dark.svg"}
for provider in providers:
    path = provider.get("path").lstrip("/")
    theme = json.loads((src / path).read_text(encoding="utf-8"))
    scheme = theme["editorScheme"].lstrip("/")
    assert ET.parse(src / scheme).getroot().get("name") == theme["name"]
    resources.update((path, scheme))

jar = root / "dist" / "Nightglass.jar"
jar.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(jar, "w") as archive:
    for path in sorted(resources):
        item = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
        item.create_system = 3
        item.external_attr = 0o100644 << 16
        archive.writestr(item, (src / path).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(jar) as archive:
    assert archive.testzip() is None and len(archive.namelist()) == 23
print(meta.findtext("name"), meta.findtext("version"), jar)
