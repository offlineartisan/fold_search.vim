#!/usr/bin/env python3
"""Direct Python ctypes parity harness for fold_search.vim."""

import ctypes
import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "libfoldsearch_rattle.so")


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    for name in ("foldsearch_rattle_fold_expr_base", "foldsearch_rattle_fold_expr_opt"):
        fn = getattr(lib, name)
        fn.argtypes = [u32_p, ctypes.c_size_t, ctypes.c_size_t, ctypes.c_size_t]
        fn.restype = ctypes.c_uint32
    return lib


def check_parity(lib):
    for matched in ([0, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]):
        arr = (ctypes.c_uint32 * len(matched))(*matched)
        for lnum in range(1, len(matched) + 1):
            for ctx in (0, 1, 2, 3, 10):
                rb = lib.foldsearch_rattle_fold_expr_base(arr, len(matched), lnum, ctx)
                ro = lib.foldsearch_rattle_fold_expr_opt(arr, len(matched), lnum, ctx)
                start = max(1, lnum - ctx)
                end = min(len(matched), lnum + ctx)
                exp = 0 if any(matched[k - 1] == 1 for k in range(start, end + 1)) else 1
                assert rb == ro == exp
    print("FFI_PARITY: PASS (clamped context window fold_expr base == opt == reference)")


if __name__ == "__main__":
    check_parity(load_lib())
