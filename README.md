<a href="https://crushlang.org/playground/#code=bGV0IGZsZWV0ID0gWyJjcnVzaCIsICJub29ub28iLCAiYWdlbnRzIiwgInN5c3RlbXMiXQpsZXQgZGlyID0gfG5hbWV8IG5hbWUgKyAiLyIKCmxldCBsaW5lID0gIiIKZm9yIGYgaW4gZmxlZXQgewogICAgbGluZSA9IGxpbmUgKyBkaXIoZikgKyAiICAiCn0KcHJpbnQobGluZSkKcHJpbnQoIkhlbGxvIGZyb20gQ3J1c2g6ICIgKyBsZW4oZmxlZXQpICsgIiBmYW1pbGllcywgbm8gYW1iaWVudCBhdXRob3JpdHkiKQo"><picture><source media="(prefers-color-scheme: dark)" srcset="session-dark.svg"><img src="session-light.svg" alt="A terminal session: crush run hello.crush prints the four project families; cargo add zandbox, crush-lang-sdk and noonoo; mayfly hatch" width="100%"></picture></a>

The picture above was laid out and painted by [noonoo](https://github.com/nixpt/noonoo), not a browser ([source](noonoo/)).

▶ [Run `hello.crush` in your browser](https://crushlang.org/playground/#code=bGV0IGZsZWV0ID0gWyJjcnVzaCIsICJub29ub28iLCAiYWdlbnRzIiwgInN5c3RlbXMiXQpsZXQgZGlyID0gfG5hbWV8IG5hbWUgKyAiLyIKCmxldCBsaW5lID0gIiIKZm9yIGYgaW4gZmxlZXQgewogICAgbGluZSA9IGxpbmUgKyBkaXIoZikgKyAiICAiCn0KcHJpbnQobGluZSkKcHJpbnQoIkhlbGxvIGZyb20gQ3J1c2g6ICIgKyBsZW4oZmxlZXQpICsgIiBmYW1pbGllcywgbm8gYW1iaWVudCBhdXRob3JpdHkiKQo): Crush compiled to WebAssembly, in a sandboxed page with no network. Or try the [games](https://crushlang.org/playground/#g-tictactoe), written in Crush by agents.

```text
nixpt/
├── crush/                     a capability-based polyglot scripting language
│   ├── crush-ast              compiler · VM · Cranelift JIT · AOT        crates.io 0.12
│   ├── crush-lsp              diagnostics + hover
│   ├── crush-vscode           editor support
│   ├── crush-notebook         .crush-nb notebooks, MCP kernel
│   ├── squeeze                one-command builds
│   ├── polish  facet          formatter, CLI parser (written in Crush)
│   └── caison                 CSON: config with confidence + annotations
├── noonoo/                    clean-room HTML/CSS engine                 crates.io 0.20
│   ├── arniko                 UI SDK + GPU compositor
│   ├── mustang                effect compositor, scene scheduler
│   └── tui-easy               ratatui shells, tabs, logs
├── agents/
│   ├── mayfly                 one task, then gone
│   ├── pheobe                 task in, branch + report out
│   ├── dejavue                repo-local memory for coding agents
│   ├── buckets                throwaway envs for any CLI tool
│   └── api-drift              public-API diffs, classified breaks
└── systems/
    ├── zandbox                Linux sandbox from pre_exec, fails closed  crates.io 0.2
    └── water-spider           GPU pods with verified teardown
```

[crush-ast](https://github.com/nixpt/crush-ast) · [noonoo](https://github.com/nixpt/noonoo) · [zandbox](https://github.com/nixpt/zandbox) · [mayfly](https://github.com/nixpt/mayfly) · [dejavue](https://github.com/nixpt/dejavue) · [crushlang.org](https://crushlang.org)
