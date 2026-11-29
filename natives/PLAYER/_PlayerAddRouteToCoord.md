---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_ADD_ROUTE_TO_COORD

```c
// 0x6D028598F91FEBEC
void _PLAYER_ADD_ROUTE_TO_COORD(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504420",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_ADD_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode 0/1, Vector3) -> void: FUN_144514ba0 is 0x0CC0's body with a coordinate target (same FUN_1428251f0 / FUN_142828bf0 split on component +0x1090); scripts call it with mode 0 when no blip exists, 0x78E4 tests it; BLIP < COORD keeps handler order before PLAYER_PED_ID"
}
```
