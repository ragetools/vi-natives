---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_CHECK_PED_TRACKED_EVENT_FROM_PED

```c
// 0x210599E39B0BDC4B
BOOL _EVENT_CHECK_PED_TRACKED_EVENT_FROM_PED(Entity p0, Entity p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C081B0",
 "calls": 720,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "bracket END_PETROL_TRAIL_DECALS..FORCE_ENTITY_AI_AND_ANIMATION_UPDATE, below _EVENT_FLUSH_ALL_EVENT_TRACKERS; (ped, otherPed, typeMask, bool) -> bool: for each of 51 event types set in the mask asks the ped's tracker at +0xc08 (FUN_141517720 switch 0..49) whether the other ped is recorded; literal masks 0x30000, 8, 0x6300317"
}
```
