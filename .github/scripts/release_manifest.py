"""Build the public update feed from a stable GitHub release, without fetching executables."""
import json
import re
import sys
from pathlib import Path

REPO = "Machimoe-hoshiyomi/Machisora-Engine-Release"
FEED = Path("release-manifest.json")
PACKAGES = {
    "windows": ("Machisora-Engine-Setup.exe", 512 * 1024**2),
    "android": ("app-release.apk", 2 * 1024**3),
}


def version(value):
    if not isinstance(value, str) or not re.fullmatch(r"v?[0-9]{1,10}\.[0-9]{1,10}\.[0-9]{1,10}", value):
        raise ValueError("Expected a stable X.Y.Z version")
    parts = tuple(map(int, value.lstrip("v").split(".")))
    if max(parts) > 2147483647:
        raise ValueError("Version number too large")
    return parts


def sections(body):
    # A heading ends at the next level 1, 2 or 3 heading. Notes are plain display text.
    result = {}
    active = None
    for line in body.splitlines():
        line = line.strip()
        if re.match(r"^#{1,3}(?:\s|$)", line):
            active = None
            match = re.fullmatch(r"###\s+(Windows|Android)(?:\s+\(([^)]+)\))?", line, re.I)
            if match:
                active = match[1].lower()
                if active in result:
                    raise ValueError("Duplicate platform heading")
                result[active] = (match[2], [])
            elif re.match(r"###\s+(Windows|Android)\b", line, re.I):
                raise ValueError("Use a heading such as ### Windows (v1.0.3)")
        elif active:
            result[active][1].append(re.sub(r"^[-*] ", "• ", line))
    if not result:
        raise ValueError("No Windows or Android release section")
    return result


def package(release, platform):
    name, limit = PACKAGES[platform]
    matches = [a for a in release["assets"] if a["name"] == name]
    if len(matches) != 1 or matches[0]["state"] != "uploaded":
        raise ValueError("Expected one uploaded " + name)
    asset = matches[0]
    url = f"https://github.com/{REPO}/releases/download/{release['tag_name']}/{name}"
    if asset.get("browser_download_url") != url:
        raise ValueError("Unexpected asset URL")
    size = asset.get("size")
    if type(size) is not int or not 0 < size <= limit:
        raise ValueError("Invalid asset size")
    digest = re.fullmatch(r"sha256:([0-9a-fA-F]{64})", asset.get("digest") or "")
    if not digest:
        raise ValueError("Missing or invalid GitHub SHA-256 for " + name)
    return {"name": name, "url": url, "size": size, "sha256": digest[1].lower()}


def generate(release, previous=None):
    if release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("Expected a published stable release")
    tag = release["tag_name"]
    current = version(tag)
    platforms = {}
    if previous:
        if previous["schema"] != 1 or previous["repository"] != REPO:
            raise ValueError("Unexpected previous manifest")
        if current < version(previous["release"]):
            raise ValueError("Refusing to roll back the published feed")
        platforms.update(previous["platforms"])

    # Keep the last package of a platform omitted from a single-platform release.
    for platform, (declared, lines) in sections(release.get("body") or "").items():
        asset = package(release, platform)
        old = platforms.get(platform)
        same = old and old["asset"]["sha256"] == asset["sha256"]
        if declared:
            number = version(declared)
        elif same and old["version"]:
            number = version(old["version"])
        else:
            # Historical release tags describe Windows. An APK may be carried over unchanged.
            number = current if platform == "windows" else None
        if number and number > current:
            raise ValueError("Platform version exceeds publication tag")
        if old and old["version"]:
            prior = version(old["version"])
            if number is None or number < prior or (same and number != prior):
                raise ValueError("Inconsistent platform version for " + platform)
        notes = "\n".join(lines).strip()
        if len(notes) > 6000:
            notes = notes[:5999] + "…"
        platforms[platform] = {
            "version": ".".join(map(str, number)) if number else None,
            "tag": tag,
            "notes": notes,
            "asset": asset,
        }
    return {"schema": 1, "repository": REPO, "release": tag, "platforms": platforms}


if __name__ == "__main__":
    source = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    prior = json.loads(FEED.read_text(encoding="utf-8")) if FEED.exists() else None
    output = generate(source, prior)
    FEED.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
