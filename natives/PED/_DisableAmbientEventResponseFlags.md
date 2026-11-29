---
ns: PED
confidence: rage.tools estimate low
---
## _DISABLE_AMBIENT_EVENT_RESPONSE_FLAGS

```c
// 0x5885467E66E0494D
void _DISABLE_AMBIENT_EVENT_RESPONSE_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC9470",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_DISABLE_AMBIENT_EVENT_RESPONSE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mask): decision-maker component FUN_144fdf400 +0x6440 sub-object, ORs mask&0xff into +0x37c; scripts pass 7 while making peds inert (with SET_BLOCKING_OF_NON_TEMPORARY_EVENTS, SET_PED_KEEP_TASK); must sort DETECT_PLAYER_SHOT_NEAR_PED < it < DISABLE_CONTROL_ACTION"
}
```
