from pathlib import Path


CI_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"


def test_ci_declares_every_p1_control() -> None:
    workflow = CI_WORKFLOW.read_text(encoding="utf-8")

    for job in ("lint:", "typecheck:", "build:", "unit:", "smoke:"):
        assert job in workflow

    for control in (
        "ruff check",
        "ruff format --check",
        "mypy app tests",
        "pytest tests/unit tests/security",
        "npm run lint",
        "npm run typecheck",
        "npm run build",
        "playwright test e2e/smoke.spec.ts",
    ):
        assert control in workflow
