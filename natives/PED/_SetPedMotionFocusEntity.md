---
ns: PED
aliases: ["_SET_PED_OBJECT_OF_INTEREST"]
confidence: rage.tools estimate low
---
## _SET_PED_MOTION_FOCUS_ENTITY

```c
// 0xB666544A553F11C4
void _SET_PED_MOTION_FOCUS_ENTITY(Ped p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA1C0",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MOTION_FOCUS_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Motion component (FUN_144d9f7c0): stores the entity handle at +0x1fb8 and clears heading state +0x1f90..+0x1fc0; a null entity sets mode 5 and clears it. Scripts set it on the player with a scene ped and clear it with default."
}
```
