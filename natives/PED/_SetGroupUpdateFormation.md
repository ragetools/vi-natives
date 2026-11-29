---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GROUP_UPDATE_FORMATION

```c
// 0x851C5AEB9521BC54
void _SET_GROUP_UPDATE_FORMATION(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD7100",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_GROUP_UPDATE_FORMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group): FUN_1459284d0 group; if state +0x1260 is 6 or 7 sets +0x12e9 |= 0x10; called right after SET_PED_AS_GROUP_LEADER/MEMBER on a new group; bracket (SET_GROUP_SEPARATION_RANGE, _SET_HEALTH_RECHARGE_MULTIPLIER); the request's meaning is guessed"
}
```
