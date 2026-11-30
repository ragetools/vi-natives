---
ns: PERSCHAR
aliases: ["_ENABLE_INTERACTION_WITH_PERSCHAR"]
confidence: rage.tools exe-ghidra-medium
---
## _ENABLE_INDEXED_PERSISTENT_CHARACTER

```c
// 0x3E8F3BB39AFBBFDF
void _ENABLE_INDEXED_PERSISTENT_CHARACTER(int perscharIndex, Hash reason);
```

## Parameters
* **perscharIndex**:
* **reason**:

## Research
```json
{
 "rva": "0x04BC9B00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "perschar record by index: removes reason hash from list +0x198, when list empties calls FUN_14011c5a0 (shared with _ENABLE/_CREATE_PERSISTENT_CHARACTER); recurses children; pair of 0x1A53, same literal hash",
 "estimate": "PERSCHAR::_ENABLE_INTERACTION_WITH_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar, hash): FUN_144fcd1c0 record, FUN_14285b810(rec, hash, 0) removes the hash from list +0x198; pair of 0x1A53; sorts before _ENABLE_PERSISTENT_CHARACTER"
}
```
