---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SUPPRESS_PED_AMBIENT_REACTIONS

```c
// 0x1FA587E85DE97A2A
void _SUPPRESS_PED_AMBIENT_REACTIONS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04509410",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SUPPRESS_PED_AMBIENT_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f5c0: under lock 0x1478b1e78 adds the ped handle to, or removes it from, a 32-slot global list (slots start as 0x1ffff), with profiling markers. Coastguard scripts set 1 on a ped and 0 before SET_PED_SHOULD_PLAY_IMMEDIATE_SCENARIO_EXIT; list's use unknown."
}
```
