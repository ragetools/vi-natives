---
ns: PED
aliases: ["_SET_PED_IS_PLAYER_ALLY"]
confidence: rage.tools estimate low
---
## _SET_PED_REGISTERED_FOR_EVENTS

```c
// 0x6FFAB5DFE61D6A06
void _SET_PED_REGISTERED_FOR_EVENTS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD83D0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_REGISTERED_FOR_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "sets bit 8 of +0x4c in ped component 0x144ef6280 and when true registers the ped for each hash of a list (FUN_143b2c500); scripts set it with _EVENT_SET_PED_BLOCKED_RESPONSES and config flag 736, clear with _EVENT_RESET_PED_RESPONSES."
}
```
