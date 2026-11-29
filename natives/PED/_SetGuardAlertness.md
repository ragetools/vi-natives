---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GUARD_ALERTNESS

```c
// 0xEFD72B9234D304F3
void _SET_GUARD_ALERTNESS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7160",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_GUARD_ALERTNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> 144be2d90: component 0xC blackboard (144e6e9f0) int key 0x9DE80C50 = value, flags 0x8000; lifeguardtower sets 2 after SET_PED_RELATIONSHIP_GROUP_HASH; between SET_GROUP_SEPARATION_RANGE and _SET_HEALTH_RECHARGE_MULTIPLIER; key name unknown"
}
```
