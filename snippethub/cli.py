import sys


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    if not argv:
        print("SnippetHub - simple snippet manager")
        print("Usage: snippethub <command> [options]")
        print("Commands:")
        print("  add      Add a new snippet")
        print("  list     List saved snippets")
        print("  search   Search snippets by text")
        print("  remove   Remove a snippet by id")
        return 0

    command = argv[0]

    if command in {"-h", "--help"}:
        return main([])

    print(f"Command '{command}' is not implemented yet.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

