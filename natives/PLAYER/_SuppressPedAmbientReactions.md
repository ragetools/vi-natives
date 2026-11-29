---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SUPPRESS_PED_AMBIENT_REACTIONS

```c
// 0x1FA587E85DE97A2A
void _SUPPRESS_PED_AMBIENT_REACTIONS(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (ped CPed, bool) -> FUN_14450f5c0: profiling markers 0x1E38902F/0xA2200812, then under lock 0x1478b1e78 adds or removes the ped in a 32-slot list DAT_1499aac20 (slots start as handle 0x1ffff); scripts set 1 then 0 with SET_PED_SHOULD_PLAY_IMMEDIATE_SCENARIO_EXIT and decorators; list consumer not read; sorts after STOP_PLAYER_TELEPORT"
}
```
