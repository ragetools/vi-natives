---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_SET_DECISION_MAKER_FLAG

```c
// 0xF646A4510EBC893F
void _PLAYER_SET_DECISION_MAKER_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504580",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_SET_DECISION_MAKER_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bool) -> void: FUN_144514ab0 writes the bool to decision-maker component (FUN_144fdf400) byte +0x5f24 of the player ped; six calls in coastguardraid; flag meaning unknown; between 0x16CA and 0xB330"
}
```
