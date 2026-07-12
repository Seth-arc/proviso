from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_PATHS = (
    REPOSITORY_ROOT / "frontend" / "src",
    REPOSITORY_ROOT / "frontend" / "index.html",
    REPOSITORY_ROOT / "frontend" / "vite.config.ts",
)
FORBIDDEN_BROWSER_KEYS = ("API_AUTH_KEY", "NIM_API_KEY", "VITE_API_KEY")


def test_frontend_source_and_config_contain_no_backend_secret_names() -> None:
    inspected: list[Path] = []

    for path in FRONTEND_PATHS:
        candidates = path.rglob("*") if path.is_dir() else (path,)
        for candidate in candidates:
            if not candidate.is_file():
                continue
            inspected.append(candidate)
            content = candidate.read_text(encoding="utf-8")
            for forbidden in FORBIDDEN_BROWSER_KEYS:
                assert forbidden not in content, f"{forbidden} found in {candidate}"

    assert inspected, "frontend source/config files must exist"
