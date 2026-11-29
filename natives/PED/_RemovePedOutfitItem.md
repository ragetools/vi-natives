---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_PED_OUTFIT_ITEM

```c
// 0xD91AA37E72B91618
void _REMOVE_PED_OUTFIT_ITEM(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8F1D0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_OUTFIT_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash): from the ped's model data (+0x20 -> +0x60, 142799490) checks two sets for the hash and removes it from the ped's ECS component (1419e50c0) or via 1427ab790"
}
```
