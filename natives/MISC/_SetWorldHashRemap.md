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
 "estimate_evidence": "(hash a, hash b): when a != b inserts a into map 0x149e25450 (beside the content-location tables) with value b; scripts pass (location hash, discoverable string hash) and (location, name hash of a Guid)."
}
```
