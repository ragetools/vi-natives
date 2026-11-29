---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_HASHED_REQUEST

```c
// 0xACB7F5570B7A3CA0
void _REMOVE_HASHED_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD5D50",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_HASHED_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (enum hash) -> under lock 0x149e40d98, FUN_140a0f4b0 finds an entry in table 0x149e40c58 and FUN_142e855e0(entry, 0) stops it; 0x4EB19B40E527C81E (lookup != 0) guards it in scripts; subsystem not identified; must sort before REMOVE_PED_DEFENSIVE_AREA"
}
```
