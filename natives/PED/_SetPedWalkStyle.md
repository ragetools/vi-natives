---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_WALK_STYLE

```c
// 0x8FF7D24E3A0C8899
void _SET_PED_WALK_STYLE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDAA60",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_WALK_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): navigation component FUN_144dd79f0 (the one _SET_PED_PATH_PROFILE uses) +0x1610 = hash when non-zero; hashes 0x7F6B81F3, 0xF28E8AD1; bracket (0x1505, _SET_PED_WETNESS_AMOUNT) leaves SET_PED_W[A-E]..; the noun is guessed"
}
```
