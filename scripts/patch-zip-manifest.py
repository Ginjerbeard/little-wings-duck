# Copies a manifest into a module zip, so the installed module points its update
# check at this repo. Usage:
#   python3 scripts/patch-zip-manifest.py <in.zip> <module.json> <out.zip>
import sys
import zipfile

src_path, manifest_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
with open(manifest_path, "rb") as handle:
    manifest = handle.read()

with zipfile.ZipFile(src_path) as src, zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as out:
    found = False
    for info in src.infolist():
        if info.is_dir():
            continue
        data = src.read(info.filename)
        name = info.filename.lstrip("./")
        if name == "module.json":
            data = manifest
            found = True
        info.filename = name
        info.compress_type = zipfile.ZIP_DEFLATED
        out.writestr(info, data)

if not found:
    sys.exit("module.json is not in the zip")

print(f"wrote {out_path}")
