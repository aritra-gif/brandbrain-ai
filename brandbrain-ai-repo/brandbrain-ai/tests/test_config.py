"""Placeholder tests for BrandBrain AI."""


def test_project_imports() -> None:
    from app.prompts import BRANDBRAIN_SYSTEM_PROMPT

    assert "BrandBrain AI" in BRANDBRAIN_SYSTEM_PROMPT
