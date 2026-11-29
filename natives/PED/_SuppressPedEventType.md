---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SUPPRESS_PED_EVENT_TYPE

```c
// 0xEB91589DF2AD15B8
void _SUPPRESS_PED_EVENT_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC4C0",
 "calls": 3111,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, type): FUN_144bde6f0 ORs bit type into the 128-bit mask +0x5ac..+0x5b8 of component FUN_144f013e0 (FUN_1411ca580); new: the type registry behind the group variant carries a priority byte and is sorted by it, the shape of an event-type table, and calls sit beside SET_BLOCKING_OF_NON_TEMPORARY_EVENTS (269 within 8 lines); bracket STOP_PED_WEAPON_FIRING_WHEN_DROPPED..TIME_SINCE_PED_LAST_SHOT le"
}
```
