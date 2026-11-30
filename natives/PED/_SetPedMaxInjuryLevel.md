---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MAX_INJURY_LEVEL

```c
// 0xFACA287A3CDA126B
void _SET_PED_MAX_INJURY_LEVEL(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD98B0",
 "calls": 36,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MAX_INJURY_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,int 0..6): FUN_144be0c30 stores the level at +0xb0 of the incapacitation config when <= +0xb4 and re-enables each health entry whose rank reaches it; scripts set 4 before TASK_KNOCKED_OUT and 1 after _FAKE_SET_PED_LOCO_INJURED. Sorts between SET_PED_MAX_HEALTH and SET_PED_MAX_MOVE_BLEND_RATIO."
}
```
