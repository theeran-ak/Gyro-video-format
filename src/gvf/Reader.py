
import json, zipfile
from pathlib import Path

def inspect_gvf(gvf_path: str):
    p = Path(gvf_path)
    with zipfile.ZipFile(p, "r") as zf:
        if "manifest.json" not in zf.namelist():
            raise ValueError("manifest.json missing")
        manifest = json.loads(zf.read("manifest.json").decode("utf-8"))
        print("Name:", manifest.get("name"))
        print("Videos:")
        for v in manifest.get("videos", []):
            size = zf.getinfo(v["src"]).file_size if v["src"] in zf.namelist() else 0
            print(f"  angle={v['angle']:>3} src={v['src']} mime={v['mime']} size={size} bytes")
    return manifest

if __name__ == "__main__":
    inspect_gvf("set.gvf")
