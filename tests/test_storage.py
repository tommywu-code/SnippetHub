from pathlib import Path

from snippethub.storage import SnippetStore


def test_add_and_list_snippets(tmp_path: Path) -> None:
    db_path = tmp_path / "snippets.json"
    store = SnippetStore(path=db_path)

    added = store.add(title="example", language="text", content="demo")
    items = list(store.all())

    assert added.id == 1
    assert len(items) == 1
    assert items[0].title == "example"


def test_search_matches_title_and_content(tmp_path: Path) -> None:
    db_path = tmp_path / "snippets.json"
    store = SnippetStore(path=db_path)

    store.add(title="hello http", language="python", content="requests.get('https://example.com')")
    store.add(title="shell helper", language="bash", content="curl https://example.com")

    results = list(store.search("example.com"))
    titles = {s.title for s in results}

    assert "hello http" in titles
    assert "shell helper" in titles

