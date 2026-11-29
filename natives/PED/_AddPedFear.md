---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_PED_FEAR

```c
// 0xD7FEAF17C2AFD118
void _ADD_PED_FEAR(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BC6410",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_ADD_PED_FEAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float, float) -> FUN_1456de0a0(ped id, a, b, 0) on component FUN_140512920 (entry list +0x68, up to 8); amounts 0.25/0.75/1.0 with 0 or 0.5; used on spawned civilians beside _SET_PED_PERSONALITY; bracket ADD_NAVMESH_REQUIRED_REGION.._ADD_PED_STAY_OUT_AREA; noun guessed (ADD_PED_STRESS would sort after ADD_PED_STAY_OUT_VOLUME)"
}
```
