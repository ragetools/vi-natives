---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_GAME_ACTION_AT_COORD

```c
// 0x4A65139BDC9381C0
void _REQUEST_GAME_ACTION_AT_COORD(Entity p0, Vector3 p1, int p2);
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
 "estimate": "PED::_REQUEST_GAME_ACTION_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vector, int) -> get-or-add ped component 0x20043 (14282f270; the sports component of 0x1782B2A3176DB5F1 / 0xE56DFA02B0C7B1A4) then 142daf210(comp, vec, int); one call, (PLAYER_PED_ID, stored vector, 0) right after 0xEFD6DB54B79843AA cancels the same component; operation word guessed; bracket REMOVE_WAYPOINT_RECORDING..REQUEST_VEHICLE_ASSET"
}
```
