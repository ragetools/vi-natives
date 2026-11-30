---
ns: PED
aliases: ["_ADD_PED_FEAR"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_PED_DRUNKNESS

```c
// 0xD7FEAF17C2AFD118
void _ADD_PED_DRUNKNESS(Ped p0, float amount, float duration);
```

## Parameters
* **p0**:
* **amount**:
* **duration**:

## Research
```json
{
 "rva": "0x04BC6410",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "adds amount to ped value index 10 (the function _SET_PED_DRUNKNESS uses) at once, or when duration > 0 queues a timed entry in a list of up to 8; scripts pass 0.25..1.0 with 0, 0.5 or 30.0",
 "estimate": "PED::_ADD_PED_FEAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float, float) -> FUN_1456de0a0(ped id, a, b, 0) on component FUN_140512920 (entry list +0x68, up to 8); amounts 0.25/0.75/1.0 with 0 or 0.5; used on spawned civilians beside _SET_PED_PERSONALITY; bracket ADD_NAVMESH_REQUIRED_REGION.._ADD_PED_STAY_OUT_AREA; noun guessed (ADD_PED_STRESS would sort after ADD_PED_STAY_OUT_VOLUME)"
}
```
