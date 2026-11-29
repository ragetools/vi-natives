---
ns: MISC
confidence: rage.tools estimate low
---
## _CACHE_COMPOUND_SPAWN_POSITION

```c
// 0x9F0DA767C013CCBF
void _CACHE_COMPOUND_SPAWN_POSITION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05EE0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CACHE_COMPOUND_SPAWN_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound/tag hash, Vector3) -> thunk 142afb2a0 appends the 16-byte position to the list +0x68/+0x6c/+0x70 of the compound record (142af9690, table DAT_147bd1b90); 107B clears that list (142afb3b0) and 0x6D8EA72D59D06D57 (GET_S.. bracket) reads entry i (142afb360); scripts pass the coords of each ped they spawn or retask for the group after _ADD_ENTITY_TAG; what the positions are f"
}
```
