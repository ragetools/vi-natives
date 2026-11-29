---
ns: PED
confidence: rage.tools estimate low
---
## _TASK_PEDS_IN_AREA_REACT

```c
// 0x109B805CBD34042B
void _TASK_PEDS_IN_AREA_REACT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDC540",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_TASK_PEDS_IN_AREA_REACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area,hash,float radius): FUN_144bde1d0 resolves the area (FUN_144f1f810) and a hash-keyed object (FUN_140c5f790, map DAT_14a9e8ae0), walks the ped pool DAT_14abb6918 for live non-player peds of that key inside radius, adds the decision-maker component 0x2001a when missing and posts an event 0x195 (FUN_1416fc2c0); scripts pass _GET_SCRIPT_AREA_BY_NAME, a hash and 3 or 50; br"
}
```
