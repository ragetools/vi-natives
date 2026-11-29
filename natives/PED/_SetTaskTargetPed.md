---
ns: PED
confidence: rage.tools estimate low
---
## _SET_TASK_TARGET_PED

```c
// 0x5360C148C87FE2BC
void _SET_TASK_TARGET_PED(Entity p0, Entity p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDBC80",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_SET_TASK_TARGET_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,ped,2-cell value): both peds resolved as CPed, FUN_144bdf090 (not decompiled: AVX) takes them and the value; scripts pass a tagged ped, PLAYER_PED_ID() and a stored 2-cell field; sorts in the S-run after 0xF14E; the earlier model word was SET_SHARED_TARGET_ENTITY"
}
```
