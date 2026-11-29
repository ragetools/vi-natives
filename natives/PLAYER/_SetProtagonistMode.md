---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PROTAGONIST_MODE

```c
// 0x3F29BC097139E9E0
void _SET_PROTAGONIST_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508860",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PROTAGONIST_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> thunk_FUN_142853590: player manager DAT_14a94b7a8, unless +0x190/+0x191 are set, writes +0x194 = value and clears +0x180; +0x194 is what 0x079CC8ACD422F8FD (shipped GET_TIME_SINCE_LAST_DEATH, so that name is doubtful) and _GET_PROTAGONIST_MODE read, and scripts call this only when 0x079C returns something else; values 0/1/3 in switches beside 0xE511; sorts SET_PLAYER_VEHIC"
}
```
