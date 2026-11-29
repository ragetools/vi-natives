---
ns: PED
confidence: rage.tools estimate low
---
## _SET_BLOOD_POOLS_ENABLED_FOR_PED

```c
// 0x6D1F986F8011C5A2
void _SET_BLOOD_POOLS_ENABLED_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD5D10",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_BLOOD_POOLS_ENABLED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 144be3990: 1439e4470/4450 clear/set mask 0xA in +0x1408 of the ped's slot object (140938fd0, table 0x14aaf40a0 +0x188); called right after _ADD_BLOOD_POOLS_FOR_PED; 0xCB20 uses mask 0xE and 0x2BDC mask 4 on the same word; SET_BLOO.. sorts after SET_BLOCKING_OF_NON_TEMPORARY_EVENTS"
}
```
