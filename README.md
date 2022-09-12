# SnippetHub

SnippetHub is a small solo side project to manage personal code snippets from the terminal.

The goal is to keep a simple CLI that lets you add, list, search, and remove snippets backed by a lightweight local storage file (JSON for now).

This project is intentionally minimal and focused on real-world usage rather than completeness or fancy features.

## Installation

For now this is just a local toy project. The easiest way to try it out is to clone the repository and install it in editable mode:

```bash
pip install -e .
```

After installation the `snippethub` command will be available on your `$PATH`.

## Basic usage

Add a new snippet (reading content from stdin):

```bash
echo "print('hello from snippets')" | snippethub add "hello snippet" -l python
```

List stored snippets:

```bash
snippethub list
```

Search snippets by text:

```bash
snippethub search hello
```

Remove a snippet by id:

```bash
snippethub remove 1
```

## Storage location

Snippets are stored in a single JSON file.

- If `SNIPPETHUB_HOME` is set, the file is created under that directory.
- Otherwise, if `XDG_CONFIG_HOME` is set, it is placed under that directory.
- As a fallback, the file lives at `~/.config/snippethub/snippethub_snippets.json`.

The format is intentionally simple so it can be inspected and backed up manually.
