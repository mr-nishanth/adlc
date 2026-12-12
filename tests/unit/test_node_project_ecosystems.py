"""Detection is dynamic: React, Express, plain JS and TS projects are all just npm projects."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.domain.dependencies.node_project import NodeProject, detect_node_project

LOCK = {"lockfileVersion": 3, "packages": {}}

PROJECTS: dict[str, tuple[dict[str, object], dict[str, str], NodeProject]] = {
    "react-vite": (
        {
            "name": "web", "private": True, "type": "module",
            "scripts": {"dev": "vite", "build": "tsc -b && vite build", "lint": "eslint .",
                        "preview": "vite preview"},
            "dependencies": {"react": "^19.0.0", "react-dom": "^19.0.0"},
            "devDependencies": {"vite": "^7.0.0", "typescript": "~5.9.0", "eslint": "^9.0.0"},
            "engines": {"node": "^20.19.0 || >=22.12.0"},
        },
        {"tsconfig.json": "{}", "src/main.tsx": ""},
        NodeProject(3, frozenset({"dev", "build", "lint", "preview"}), True),
    ),
    "express": (
        {
            "name": "api", "version": "1.0.0", "main": "server.js",
            "scripts": {"start": "node server.js", "test": "jest"},
            "dependencies": {"express": "^4.21.0"},
            "engines": {"node": ">=18"},
        },
        {"server.js": "", "routes/users.js": ""},
        NodeProject(3, frozenset({"start", "test"}), False),
    ),
    "plain-js": (
        {"name": "lib", "version": "2.0.0"},
        {"index.js": ""},
        NodeProject(3, frozenset(), False),
    ),
    "typescript": (
        {
            "name": "tslib", "scripts": {"typecheck": "tsc --noEmit", "build": "tsc"},
            "devDependencies": {"typescript": "^5.6.0"},
        },
        {"tsconfig.json": "{}", "src/index.ts": ""},
        NodeProject(3, frozenset({"typecheck", "build"}), True),
    ),
}  # fmt: skip


@pytest.mark.parametrize("kind", PROJECTS)
def test_each_kind_of_node_repository_is_detected_from_its_own_files(
    tmp_path: Path, kind: str
) -> None:
    package, extra, expected = PROJECTS[kind]
    (tmp_path / "package.json").write_text(json.dumps(package))
    (tmp_path / "package-lock.json").write_text(json.dumps(LOCK))
    for name, text in extra.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    assert detect_node_project(tmp_path) == expected
