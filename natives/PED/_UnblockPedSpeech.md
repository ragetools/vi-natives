---
ns: PED
confidence: rage.tools estimate low
---
## _UNBLOCK_PED_SPEECH

```c
// 0x6D7347397E589D74
void _UNBLOCK_PED_SPEECH(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDC8C0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_UNBLOCK_PED_SPEECH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): FUN_144bddab0 -> FUN_144632370(ecs id) -> FUN_141223540(id,1) object +0x198 = 0; called after CLEAR_PED_TASKS_IMMEDIATELY / _CLEAR_VEHICLE_TASKS and before new tasks; bracket after 0x7953/0x14D7 (the suppressed-event clears) and before 0xF2BC / _UNEQUIP_PED_ITEM, so UNB..UNE; the earlier model word, field meaning unknown"
}
```
