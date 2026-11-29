---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PARACHUTE_AUTO_DEPLOY_HEIGHT_FOR_PLAYER

```c
// 0xBFECBD7BB26944AA
void _SET_PARACHUTE_AUTO_DEPLOY_HEIGHT_FOR_PLAYER(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506E80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PARACHUTE_AUTO_DEPLOY_HEIGHT_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,float) -> FUN_144511c00: player-info +0x10c8 subobject, FUN_14352e810(sub, float); coastguardstealhelis passes 600.0 with ped config flags 951/596 before a heli steal"
}
```
