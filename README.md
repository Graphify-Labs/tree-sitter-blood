<p align="center">
  <a href="https://github.com/Graphify-Labs/tree-sitter-blood"><img src="https://raw.githubusercontent.com/Graphify-Labs/tree-sitter-blood/master/assets/banner.png" alt="tree-sitter-blood" width="100%"></a>
</p>

<p align="center">
  <a href="https://graphify.com"><b>Website</b></a> &nbsp;&middot;&nbsp;
  <a href="https://docs.graphify.com"><b>Docs</b></a> &nbsp;&middot;&nbsp;
  <a href="https://discord.gg/graphify"><b>Discord</b></a> &nbsp;&middot;&nbsp;
  <a href="https://www.youtube.com/@graphifylabs"><b>YouTube</b></a> &nbsp;&middot;&nbsp;
  <a href="https://www.linkedin.com/company/graphify-labs"><b>LinkedIn</b></a> &nbsp;&middot;&nbsp;
  <a href="https://github.com/Graphify-Labs"><b>GitHub</b></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/tree-sitter-blood/"><img src="https://img.shields.io/pypi/v/tree-sitter-blood.svg" alt="PyPI version"></a>
  <a href="https://pepy.tech/project/tree-sitter-blood"><img src="https://static.pepy.tech/badge/tree-sitter-blood" alt="PyPI downloads"></a>
  <a href="LICENSE"><img src="https://img.shields.io/pypi/l/tree-sitter-blood.svg" alt="License: MIT"></a>
</p>

A [tree-sitter](https://tree-sitter.github.io/) grammar for the
[Blood](https://github.com/anomalyco/blood) programming language, packaged with
ready-to-use Python bindings.

Blood is a systems language from [Anomaly](https://github.com/anomalyco):
compile-time memory safety, no garbage collector, and no lifetime syntax. Its
surface is Rust-like (`fn` / `struct` / `enum` / `trait` / `impl` / `type` /
`const` items, `obj.method()` calls, full-path references such as
`std.sys.Fs.open()` in place of imports) with a few Blood-specific additions:
`service` / `layer` / `bundle` items, effect clauses
(`needs { ... }` / `fails { ... }` / `provide { ... }`) between a function's
return type and its body, string interpolation (`"${expr}"`), and
identifier-prefixed string interpolators such as `sql"... $id ..."`.

This repository is a fork of Anomaly's preview grammar
(`editors/tree-sitter`), kept in sync with the language and extended with a
packaged, installable Python binding so tools can parse `.blood` sources without
building the grammar themselves.

> **Built for [graphify](https://github.com/Graphify-Labs/graphify)**, a
> code-to-graph tool that uses this grammar to turn a `.blood` codebase into a
> queryable knowledge graph (functions, types, and the calls between them). The
> grammar is standalone and MIT, so it is just as useful on its own for editor
> integrations, linters, formatters, or any tool that needs to walk Blood code.

## Install

The Python binding builds the parser from source (a C compiler is required):

```sh
pip install .
```

It is a standard [py-tree-sitter](https://github.com/tree-sitter/py-tree-sitter)
language binding and exposes the grammar as a `PyCapsule` via `language()`.

## Usage

```python
import tree_sitter_blood
from tree_sitter import Language, Parser

parser = Parser(Language(tree_sitter_blood.language()))
tree = parser.parse(open("foo.blood", "rb").read())
root = tree.root_node
```

Named fields make the tree easy to walk. For example, a function's name,
parameters, return type and body are all addressable fields:

```python
for node in root.children:
    if node.type == "fn_item":
        name = node.child_by_field_name("name")
        params = node.child_by_field_name("parameters")
        body = node.child_by_field_name("body")
```

## What it parses

Items: `namespace`, `fn` (free functions and `impl` / `trait` methods),
`struct`, `enum` (with payload-carrying variants), `trait`, `impl`
(`impl Trait for Type`), `type`, `const`, `service`, `layer`, `bundle`,
`test` / `prop`, and `package.blood` / `workspace.blood` manifests.

Expressions and types: member access, call and construct expressions, generic
type arguments, effect clauses, string interpolation, raw identifiers
(`r#type`), and the other constructs of the language surface. A small external
scanner (`src/scanner.c`) handles the context-sensitive tokens the grammar
cannot express directly.

### Coverage

The grammar parses the full public Blood source corpus (roughly 6,500 files)
end to end, with only a handful of files hitting an `ERROR` node, parsing at
several hundred files per second. It is used in production by
[graphify](https://github.com/Graphify-Labs/graphify) to build an AST-accurate
code graph for Blood projects.

## Layout

- `grammar.js` -- the grammar definition.
- `src/` -- the generated parser (`parser.c`, `grammar.json`,
  `node-types.json`) and the external scanner (`scanner.c`).
- `queries/` -- highlight, bracket, indent and outline queries.
- `bindings/python/` -- the Python binding.
- [`AGENTS.md`](AGENTS.md) -- a concise, structured version of this guide for
  coding agents (Claude Code, Codex, opencode).

To regenerate the parser after editing `grammar.js`:

```sh
tree-sitter generate
```

## Related

- [blood-vectors](https://github.com/monerostar/blood-vectors) -- a versioned
  fixture corpus of small Blood programs for grammar commit e0e3c10:
  mechanical expected parse trees, captured `blood check` / `blood lint`
  outcomes at blood 0.0.26, a stdlib loader, and checksums.

## License

MIT. This grammar is a fork of the Blood tree-sitter grammar by Anomaly, used
under the MIT License; the original copyright notice is retained in
[`LICENSE`](LICENSE), and the fork's modifications and Python bindings are
described in [`NOTICE`](NOTICE).
