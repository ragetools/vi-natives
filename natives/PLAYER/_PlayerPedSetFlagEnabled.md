---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_PED_SET_FLAG_ENABLED

```c
// 0x33C12DA87A6E1196
void _PLAYER_PED_SET_FLAG_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045044E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_PED_SET_FLAG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bool) -> void: FUN_144514b60 stores !bool in bit 0 of player ped component (FUN_144da6540) +0x1008; one call beside relationship-group and health-config setters; what the bit gates is unknown; sorts PLAYER_PED_ID..0x16CA"
}
```
