# Target Sheet — `tjdevries/fold_search.vim`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/fold_search.vim` (default branch: `master`, base commit `366b078`)
- **Fork:** `https://github.com/offlineartisan/fold_search.vim`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2017 TJ DeVries; zero copyleft headers)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** None (`[]`)

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim / Vim (`autoload/fold_search.vim`) | Vimscript `&foldexpr` | Neovim v0.12.6 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`, Vader suite) |
| Rattle x86-64 reference | Compiled `libfoldsearch_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Configuration Options
- `b:foldsearch.context` (default `1`, configurable integer >= 0)
- `settings.smartcase_matching_enabled` (default `v:true`)

## 4. Shipped-Build Impact Truth Table
- `autoload/fold_search.vim` (`fold_search#default_fold_expr`) — evaluated by Vim for every line in the buffer while fold search is active.

## 5. Exactness Contract
- **Regime A (Exact 1-based line-range bounds):** Clamps `[startline, endline]` to `[1, line('$')]` so `getline(startline, endline)` never receives `startline <= 0`.

## 6. Role of Rattle
- `foldsearch_base` and `foldsearch_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove `1 <= startline <= lnum <= endline <= last_line` and exact window-match fold evaluation.
