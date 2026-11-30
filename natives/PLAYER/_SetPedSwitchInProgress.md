---
ns: PLAYER
aliases: ["_SET_PED_KNOCKOUT_SEQUENCE_ACTIVE"]
confidence: rage.tools estimate low
---
## _SET_PED_SWITCH_IN_PROGRESS

```c
// 0xA57D0A7C46C570F5
void _SET_PED_SWITCH_IN_PROGRESS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90E40",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PED_SWITCH_IN_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "143e95dd0 stores the bool in global byte 0x1498f84a8, read by 14289c4f0 and returned by getter 0xDDDB; one script sets 1 after _CHANGE_PLAYER_TO_PED and claiming the perschar, 0 when it ends",
 "scripthook_vi_guess": "SET_MISSION_FLAG",
 "scripthook_vi_confidence": "inferred-medium"
}
```
