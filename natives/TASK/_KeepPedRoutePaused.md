---
ns: TASK
aliases: ["_KEEP_PED_TASK"]
confidence: rage.tools estimate low
---
## _KEEP_PED_ROUTE_PAUSED

```c
// 0xB6B00B5C2A0CCECA
void _KEEP_PED_ROUTE_PAUSED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C1090",
 "calls": 237,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_KEEP_PED_ROUTE_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f37a0(ped,bool): finds task 0xDE (same as 0x7CB0) and writes the bool to task+0x1C0; scripts pass 1 when the player is far or waypoint progress >= 7, 0 when close (then cap move blend ratio): a wait/pause flag"
}
```
