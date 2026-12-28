# Flow Ledger — `tjdevries/fold_search.vim`

## License & Policy Gate
- Root license: MIT; target file (`autoload/fold_search.vim`): MIT, zero copyleft headers.
- AI policy: none declared; open PRs touching target files: none.

## Proved Rattle Crates (x86-64 Linux)
- `//base:foldsearch_base` (`foldsearch_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:foldsearch_opt` (`foldsearch_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:foldsearch_bridge` + `//:libfoldsearch_rattle.so`: built (`-O3`, whole-program), 2 exported C ABI symbols.
- Planted-bug check on Rattle `foldsearch_base`: reverting to upstream `if lnum > 1 { lnum - ctx } else { lnum }` rejected by proof checker; restored to GREEN.

## Direct Python `ctypes` FFI Parity
- `FFI_PARITY`: PASS (`clamped context window fold_expr base == opt == reference`).

## Correctness Fix Branch (`fix/clamp-context-startline`)
- Recorded RED on unmodified `upstream/master` (`366b078`):
  - Buffer `['alpha', 'needle', 'gamma', 'delta', 'epsilon']`, `b:foldsearch = {'context': 3}`, `@/ = 'needle'`:
    `LINE1_FOLD=0 LINE2_FOLD=1 LINE3_FOLD=0` — line 2 (`'needle'`) was falsely folded (`1`) because `startline = 2 - 3 = -1` caused `getline(-1, 5)` to return `[]`.
- Fixed and verified GREEN (1/1 Vader case, 6/6 assertions PASSED).
