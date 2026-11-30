---
ns: PED
aliases: ["_REQUEST_GAME_ACTION_AT_COORD"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_GAME_ACTION_AT_COORD

```c
// 0x4A65139BDC9381C0
void _REQUEST_PED_GAME_ACTION_AT_COORD(Ped p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8D5D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_GAME_ACTION_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, vector, int) get-or-adds ped component 0x20043 (14282f270, the component of _SET_SPORTS_PED_FLAG) and passes vec and int to 142daf210; one call on PLAYER_PED_ID after _CANCEL_PED_ACTIONS"
}
```
