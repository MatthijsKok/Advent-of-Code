# Advent of Code 2026 in Lean

From `2026/lean/`, build and run the puzzle runner:
```sh
lake exe aoc
```

Run checking:  
```sh
lake build
```
Lint the runner and all registered day modules:
```sh
lake lint
```

When adding a day, add its module (e.g. `"Day02.Solution"`) to the `Days` library’s `roots` in `lakefile.toml`. This includes it in both the default build and lint runs.
