---
ns: PED
aliases: ["_SET_PED_RELATIONSHIP_TARGET"]
confidence: rage.tools estimate low
---
## _SET_PED_SCRIPTED_BEHAVIOUR_PROFILE

```c
// 0x55B556B1A49A69CE
void _SET_PED_SCRIPTED_BEHAVIOUR_PROFILE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8450",
 "calls": 59,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_SCRIPTED_BEHAVIOUR_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "writes +0x1058 of component 0x2000f (sibling of 0x27BE at +0x1040); scripts pass a hash before TASK_COMBAT_HATED_TARGETS and reset it to 0 on a timer. Meaning guessed."
}
```
