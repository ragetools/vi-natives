---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SPORTS_PED_DATA

```c
// 0x96FB48A4A6113751
void _SET_SPORTS_PED_DATA(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91390",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_SPORTS_PED_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, script struct) -> ped component 0x20043 (same as 0x1782B2A3176DB5F1), 142dae090 copies the struct (pointer+8) into +0x1f0 via 142dadce0; minigolf, basketballchallengedowntown and sports framework 0x9EDAAB12; content of the struct unknown"
}
```
