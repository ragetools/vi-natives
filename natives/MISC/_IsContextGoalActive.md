---
ns: MISC
aliases: ["_IS_ANY_TAG_NAME_REGISTERED"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_CONTEXT_GOAL_ACTIVE

```c
// 0x5BCEDE49ECAADB25
BOOL _IS_CONTEXT_GOAL_ACTIVE(Hash goalContext);
```

## Parameters
* **goalContext**:

## Return value

## Research
```json
{
 "rva": "0x03C0D770",
 "calls": 99,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> swiss-table membership test on DAT_147bc5d50/58 (0x20-byte slots). Scripts call ACTIVATE_GOAL_CONTEXT(h) only when it returns false for the same h, and return early when true. IS_GOAL_CONTEXT_ACTIVE would sort outside the window.",
 "estimate": "SCRIPT::_IS_ANY_TAG_NAME_REGISTERED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 140a31520 is a swiss-table membership test on DAT_147bc5d50/58 (0x210-byte groups, 0x20-byte slots), inside the TAG registry singleton DAT_147bc51d0 (+0xb80) and written by 142a1e8c0 in the registry code; callers pass name hashes (0xFBB96824, 0x0882B022) and Global_5D0 and return early when true; must sort in HAS_ROUTE..IS_ENTITY_A_MISSION_ENTITY"
}
```
