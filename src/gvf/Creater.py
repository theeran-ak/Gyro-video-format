import json, mimetypes, os, zipfile
from pathlib import Path
from typing import List, Dict, Union

def _guess_mime(path: Union[str, Path]) -> str:
    m, _ = mimetypes.guess_type(str(path))
    return m or "application/octet-stream"

def create_gvf(
    output_path: Union[str, Path],
    angle_to_video: Dict[int, Union[str, Path]],
    *,
    name: str = "Gyro Video Set",
    default_angle: int = 0,
    snap: int = 45,
    loop: bool = True,
    autoplay: bool = True,
    extra_labels: Dict[int, str] = None
) -> Path:
    """
    Create a .gvf bundle.
    angle_to_video: {angle_in_degrees: "/path/to/video"}
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Validate inputs
    if not angle_to_video:
        raise ValueError("angle_to_video must map at least one angle to a video path.")
    videos_meta: List[Dict] = []
    for angle, vpath in angle_to_video.items():
        if not (0 <= int(angle) <= 359):
            raise ValueError(f"Angle {angle} out of range 0–359.")
        vpath = Path(vpath)
        if not vpath.exists():
            raise FileNotFoundError(f"Video not found: {vpath}")
        videos_meta.append({
            "angle": int(angle),
            "src": f"media/{vpath.name}",
            "mime": _guess_mime(vpath),
            "label": (extra_labels or {}).get(int(angle), f"angle-{int(angle)}")
        })

    manifest = {
        "version": "1.0",
        "name": name,
        "default_angle": int(default_angle),
        "videos": sorted(videos_meta, key=lambda x: x["angle"]),
        "snap": int(snap),
        "loop": bool(loop),
        "autoplay": bool(autoplay)
    }

    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        # write manifest
        zf.writestr("manifest.json", json.dumps(manifest, indent=2))
        # write media files
        for v in videos_meta:
            src_path = next(p for a,p in angle_to_video.items() if int(a)==v["angle"])
            zf.write(src_path, v["src"])

    return output_path
if __name__ == "__main__":
    # Example usage
    bundle = create_gvf(
        "set.gvf",
        {
            0:   "D:\\Gyro Video Format\\src\\media\\front.mp4",
            90:  "D:\\Gyro Video Format\\src\\media\\right.mp4",
            270: "D:\\Gyro Video Format\\src\\media\\left.mp4"
        },
        name="Demo Rig",
        default_angle=0,
        snap=45,
        loop=True,
        autoplay=True,
        extra_labels={0: "Front", 90: "Right", 270: "Left"}
    )
    print("Created:", bundle.resolve())