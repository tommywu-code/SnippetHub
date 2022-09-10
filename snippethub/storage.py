from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, List, Optional


DEFAULT_DB_NAME = "snippethub_snippets.json"


@dataclass
class Snippet:
    id: int
    title: str
    language: str
    content: str


class SnippetStore:
    def __init__(self, path: Optional[Path] = None) -> None:
        self._path = path or self._default_path()
        self._snippets: List[Snippet] = []
        self._loaded = False

    def _default_path(self) -> Path:
        base = os.environ.get("SNIPPETHUB_HOME")
        if base:
            return Path(base).expanduser() / DEFAULT_DB_NAME

        config_home = os.environ.get("XDG_CONFIG_HOME")
        if config_home:
            base_dir = Path(config_home).expanduser()
        else:
            base_dir = Path.home() / ".config"

        return base_dir / "snippethub" / DEFAULT_DB_NAME

    def _ensure_loaded(self) -> None:
        if self._loaded:
            return
        self._path.parent.mkdir(parents=True, exist_ok=True)
        if self._path.exists():
            with self._path.open("r", encoding="utf-8") as f:
                raw = json.load(f)
            self._snippets = [Snippet(**item) for item in raw]
        else:
            self._snippets = []
        self._loaded = True

    def all(self) -> Iterable[Snippet]:
        self._ensure_loaded()
        return list(self._snippets)

    def add(self, title: str, language: str, content: str) -> Snippet:
        self._ensure_loaded()
        next_id = (max((s.id for s in self._snippets), default=0) + 1)
        snippet = Snippet(id=next_id, title=title, language=language, content=content)
        self._snippets.append(snippet)
        self._save()
        return snippet

    def remove(self, snippet_id: int) -> bool:
        self._ensure_loaded()
        before = len(self._snippets)
        self._snippets = [s for s in self._snippets if s.id != snippet_id]
        removed = len(self._snippets) != before
        if removed:
            self._save()
        return removed

    def search(self, text: str) -> Iterable[Snippet]:
        self._ensure_loaded()
        text_lower = text.lower()
        return [
            s
            for s in self._snippets
            if text_lower in s.title.lower()
            or text_lower in s.language.lower()
            or text_lower in s.content.lower()
        ]

    def _save(self) -> None:
        data = [asdict(s) for s in self._snippets]
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with self._path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
