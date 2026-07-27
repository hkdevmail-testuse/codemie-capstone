import hashlib
import os
import shutil
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
DIST_DIR = PROJECT_ROOT / "dist"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_clean_dist() -> None:
    if DIST_DIR.exists():
        # On Windows antivirus/indexers can briefly lock files; ignore failures.
        shutil.rmtree(DIST_DIR, ignore_errors=True)
    DIST_DIR.mkdir(parents=True, exist_ok=True)


def build_zip(app_version: str) -> Path:
    artifact = DIST_DIR / f"personal-expense-tracker-{app_version}.zip"

    with ZipFile(artifact, "w", compression=ZIP_DEFLATED) as zf:
        # Include app sources
        for p in SRC_DIR.rglob("*"):
            if p.is_dir():
                continue
            rel = p.relative_to(PROJECT_ROOT)
            zf.write(p, rel.as_posix())

        # Add lightweight runtime docs
        readme = PROJECT_ROOT / "README.md"
        if readme.exists():
            zf.write(readme, "README.md")

    return artifact


def main() -> int:
    app_version = os.environ.get("APP_VERSION", "0.1.0")

    if not SRC_DIR.exists():
        print("ERROR: src/ directory not found", file=sys.stderr)
        return 2

    ensure_clean_dist()
    artifact = build_zip(app_version)
    digest = sha256_file(artifact)

    manifest = DIST_DIR / "manifest.txt"
    manifest.write_text(
        "\n".join(
            [
                f"artifact={artifact.name}",
                f"sha256={digest}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"Built artifact: {artifact}")
    print(f"SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
