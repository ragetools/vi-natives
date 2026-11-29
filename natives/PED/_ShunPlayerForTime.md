---
ns: PED
confidence: rage.tools estimate low
---
## _SHUN_PLAYER_FOR_TIME

```c
// 0xBCFB5D1318C82A0E
void _SHUN_PLAYER_FOR_TIME(Entity p0, int p1, unsigned int p2);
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
 "estimate_evidence": "confidence:low: (ped, player index, ms): ped component 0x2b (FUN_144f3aef0), FUN_143c8d670 sets an expiry (now + ms) for entry type 0x21 keyed by the player in the list at +0x4a8 (FUN_1453aaea0/140733e00); called with GET_PLAYER_INDEX and 15000/60000 ms on tagged peds; what type 0x21 is is unknown; must sort after 0x62F1 and before SPAWNPOINTS_"
}
```
