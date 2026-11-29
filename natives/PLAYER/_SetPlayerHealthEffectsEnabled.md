---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_HEALTH_EFFECTS_ENABLED

```c
// 0xB47AFE1F79A7F3AB
void _SET_PLAYER_HEALTH_EFFECTS_ENABLED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507F50",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_HEALTH_EFFECTS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool,bool) -> FUN_144510a60: FUN_142b81090(ped,10,b), injury/damage objects (FUN_141a596c0, FUN_144db7b80, FUN_14525f330), then FUN_1433322d0(0,b) and FUN_1444fb890(0,b,b2); shared calls (ped,1,p1) and restores full health when p1 is 0"
}
```
