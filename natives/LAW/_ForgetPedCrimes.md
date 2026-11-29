---
ns: LAW
confidence: rage.tools estimate low
---
## _FORGET_PED_CRIMES

```c
// 0x9016459C981FF906
void _FORGET_PED_CRIMES(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E824F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_FORGET_PED_CRIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed): 0x143eb9720 takes the ped law component (0x1420a0320, ECS +0x9c) and calls vfunc +8 of its object at +0x1760; scripts call it on the player with _CLEAR_CRIME_RECORD_FOR_PED, CANCEL_ALL_POLICE_REPORTS and CLEAR_PLAYER_WANTED_LEVEL; what +0x1760 holds is not shown; bracket DISABLE_INTERIOR..GET_LINE_PLANE_INTERSECTION"
}
```
