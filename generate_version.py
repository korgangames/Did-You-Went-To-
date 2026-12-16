"""
Generate and refresh version.json for Turkey Travel Map OTA in-app auto-updates.
Computes SHA-256 checksums and file sizes for all web assets so Android APK
and Windows EXE clients can verify and apply updates in-place without reinstalling.
"""

import hashlib
import json
from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
VERSION_FILE = ROOT_DIR / "version.json"

DEFAULT_VERSION = "1.9.6"
DEFAULT_APK_CODE = 196
DEFAULT_EXE_VERSION = "1.9.6.0"
DEFAULT_BASE_URL = "https://raw.githubusercontent.com/korgangames/Did-You-Went-To-/main/"
DEFAULT_NOTES = (
    "Added Chronological Date Gradient map coloring mode (earliest visits in green to "
    "most recent in red using each city's first visit) with a sliding-pill toolbar switch, "
    "and upgraded Geographic Map with real Satellite Terrain & Physical Relief imagery."
)

OTA_FILES = [
    "index.html",
    "style.css",
    "app.js",
    "turkey-data.js",
    "manifest.json",
    "icon.svg",
    "favicon.svg",
    "favicon.ico",
    "favicon-16x16.png",
    "favicon-32x32.png",
    "apple-touch-icon.png",
    "icon-192.png",
    "icon-512.png",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def build_manifest(
    version: str | None = None,
    apk_version_code: int | None = None,
    exe_version: str | None = None,
    notes: str | None = None,
    released_at: str | None = None,
    base_url: str | None = None,
) -> dict:
    existing = {}
    if VERSION_FILE.exists():
        try:
            existing = json.loads(VERSION_FILE.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    ver = version or existing.get("version") or DEFAULT_VERSION
    parts = [int(p) for p in ver.split(".")[:3]] if ver else [1, 9, 5]
    derived_code = parts[0] * 100 + parts[1] * 10 + parts[2] if len(parts) == 3 else DEFAULT_APK_CODE

    manifest = {
        "version": ver,
        "apkVersionCode": apk_version_code or existing.get("apkVersionCode") or derived_code,
        "exeVersion": exe_version or existing.get("exeVersion") or f"{ver}.0",
        "releasedAt": released_at or existing.get("releasedAt") or date.today().isoformat(),
        "notes": notes or existing.get("notes") or DEFAULT_NOTES,
        "baseUrl": base_url or existing.get("baseUrl") or DEFAULT_BASE_URL,
        "files": {},
    }

    for fname in OTA_FILES:
        fpath = ROOT_DIR / fname
        if fpath.exists():
            manifest["files"][fname] = {
                "sha256": sha256_file(fpath),
                "size": fpath.stat().st_size,
            }

    VERSION_FILE.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    m = build_manifest(
        version=DEFAULT_VERSION,
        apk_version_code=DEFAULT_APK_CODE,
        exe_version=DEFAULT_EXE_VERSION,
        released_at=date.today().isoformat(),
        notes=DEFAULT_NOTES,
        base_url=DEFAULT_BASE_URL,
    )
    print(f"Generated {VERSION_FILE} (v{m['version']}, {len(m['files'])} files hashed)")
