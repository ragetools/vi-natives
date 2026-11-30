---
ns: PED
confidence: rage.tools estimate low
---
## _SHUN_PLAYER_FOR_TIME

```c
// 0xBCFB5D1318C82A0E
void _SHUN_PLAYER_FOR_TIME(Ped p0, int p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDC020",
 "calls": 96,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SHUN_PLAYER_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bde970: ped component 0x2b list +0x4a8 (shared with _SET_PLAYER_GREET_DISABLED_FOR_PED), sets expiry now+ms for interaction type 0x21 keyed by the player and fires an event. Scripts pass GET_PLAYER_INDEX() and 15000/60000."
}
```
