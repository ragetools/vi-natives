---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_FACIAL_IDLE_ANIM

```c
// 0xA87E58867CC7A463
void _RESET_PED_FACIAL_IDLE_ANIM(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4DC0",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_FACIAL_IDLE_ANIM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_144be4460: component slot 0x21 (FUN_144f664d0, the slot 0x4983A0AA5394A213 reads) -> FUN_140392ef0(comp, 1) and clears +0x10 bit 0; called near SET_PED_CAN_PLAY_GESTURE_ANIMS and TASK_CLEAR_LOOK_AT; the noun is a guess"
}
```
