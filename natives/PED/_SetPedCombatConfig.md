---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_COMBAT_CONFIG

```c
// 0x8CC3E571D2F493D1
void _SET_PED_COMBAT_CONFIG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7B40",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_COMBAT_CONFIG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash): FUN_140a0f4b0 looks the hash up in definition map DAT_149e40c58 (entry flag +0x1e0 bit 2), FUN_141511b60 stores it on component 0x2000f, null resets +0x1be0; getter twin 0xBF2AA3CD5056E70C sits between _GET_PED_COMBAT_ATTRIBUTE and GET_PED_COMBAT_MOVEMENT; scripts pass enum-boxed hashes; noun unknown, bracket SET_PED_COMBAT_BEHAVIOUR..SET_PED_COMBAT_INFO"
}
```
