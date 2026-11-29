---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_WORLD_HASH_REMAP

```c
// 0xEDE645B8F66C2A6D
void _SET_WORLD_HASH_REMAP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8CB0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_WORLD_HASH_REMAP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash a, hash b): 0x143cdc6b0, when a != b, inserts a into map 0x149e25450 (beside the location table) and stores b as its value; scripts pass (record hash, value) and (p1, 0xFDE509DAE3D96C66(guid)); placeholder name"
}
```
