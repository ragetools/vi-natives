---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OVERRIDE_PED_BLOOD_FLAGS

```c
// 0xCB20DACD0159ED93
void _SET_OVERRIDE_PED_BLOOD_FLAGS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7650",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_OVERRIDE_PED_BLOOD_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 144be2700: 1439e4470/4450 clear/set mask 0xE in +0x1408 of the ped's slot object (table 0x14aaf40a0), the word 0x6D1F (mask 0xA, beside _ADD_BLOOD_POOLS_FOR_PED) also writes; robbergetawaydriver toggles it on a driver; must sort < 0x2BDC < SET_PED_ACCURACY; meaning guessed"
}
```
