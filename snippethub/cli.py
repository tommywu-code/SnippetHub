from __future__ import annotations

import argparse
import sys
from textwrap import dedent

from .storage import SnippetStore


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    parser = _build_parser()
    args = parser.parse_args(argv)

    store = SnippetStore()

    if args.command == "add":
        return _cmd_add(store, args)
    if args.command == "list":
        return _cmd_list(store, args)
    if args.command == "search":
        return _cmd_search(store, args)
    if args.command == "remove":
        return _cmd_remove(store, args)

    parser.print_help()
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="snippethub",
        description="Tiny CLI to keep personal code snippets locally.",
    )

    sub = parser.add_subparsers(dest="command")

    add_p = sub.add_parser("add", help="Add a new snippet")
    add_p.add_argument("title", help="Short title for the snippet")
    add_p.add_argument(
        "-l",
        "--language",
        default="text",
        help="Programming language or format (default: text)",
    )
    add_p.add_argument(
        "-c",
        "--content",
        help="Snippet content. If omitted, read from stdin.",
    )

    list_p = sub.add_parser("list", help="List saved snippets")
    list_p.add_argument(
        "-l",
        "--language",
        help="Filter by language",
    )
    list_p.add_argument(
        "--show-body",
        action="store_true",
        help="Print full snippet body instead of a single-line preview.",
    )

    search_p = sub.add_parser("search", help="Search snippets by text")
    search_p.add_argument("query", help="Search text")

    remove_p = sub.add_parser("remove", help="Remove a snippet by id")
    remove_p.add_argument("id", type=int, help="Snippet id to remove")

    return parser


def _cmd_add(store: SnippetStore, args: argparse.Namespace) -> int:
    content = args.content
    if content is None:
        content = sys.stdin.read()

    snippet = store.add(title=args.title, language=args.language, content=content)
    print(f"Saved snippet #{snippet.id}: {snippet.title} ({snippet.language})")
    return 0


def _cmd_list(store: SnippetStore, args: argparse.Namespace) -> int:
    snippets = list(store.all())
    if args.language:
        snippets = [s for s in snippets if s.language.lower() == args.language.lower()]

    if not snippets:
        print("No snippets saved yet.")
        return 0

    for s in snippets:
        if args.show_body:
            print(
                dedent(
                    f"""
                    ----
                    [{s.id}] {s.title} ({s.language})
                    {s.content.rstrip()}
                    """
                ).strip()
            )
        else:
            preview = s.content.strip().splitlines()[:1]
            first_line = preview[0] if preview else ""
            print(f\"[{s.id}] {s.title} ({s.language}) - {first_line}\")
    return 0


def _cmd_search(store: SnippetStore, args: argparse.Namespace) -> int:
    results = list(store.search(args.query))
    if not results:
        print("No matching snippets found.")
        return 0

    for s in results:
        print(
            dedent(
                f"""
                ----
                [{s.id}] {s.title} ({s.language})
                {s.content.rstrip()}
                """
            ).strip()
        )
    return 0


def _cmd_remove(store: SnippetStore, args: argparse.Namespace) -> int:
    removed = store.remove(args.id)
    if not removed:
        print(f"No snippet found with id {args.id}.")
        return 1
    print(f"Removed snippet #{args.id}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
