#ifndef FOLDSEARCH_RATTLE_H
#define FOLDSEARCH_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

uint32_t foldsearch_rattle_fold_expr_base(
    const uint32_t *matched_ptr, size_t matched_len, size_t lnum, size_t ctx);

uint32_t foldsearch_rattle_fold_expr_opt(
    const uint32_t *matched_ptr, size_t matched_len, size_t lnum, size_t ctx);

#ifdef __cplusplus
}
#endif

#endif /* FOLDSEARCH_RATTLE_H */
