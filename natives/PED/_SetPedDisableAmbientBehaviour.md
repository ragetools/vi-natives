---
ns: PED
aliases: ["_SET_PED_DESIRES_GROUP"]
confidence: rage.tools estimate low
---
## _SET_PED_DISABLE_AMBIENT_BEHAVIOUR

```c
// 0x9985AF28452D5CEE
void _SET_PED_DISABLE_AMBIENT_BEHAVIOUR(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8BC0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DISABLE_AMBIENT_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144be12d0 writes the bool to a record flag bit 19 (FUN_141b61240, notifies listeners), ped component FUN_144fa1860 +0xe40 bit 12, FUN_144da10f0 +0x60 bit 0, then refreshes a nav/collision object (FUN_1403e6730..FUN_144145430); bracket _SET_PED_DIES_WHEN_INJURED / 0x307E < x < _SET_PED_DRUNKNESS forces SET_PED_DI..SET_PED_DR; meaning unknown"
}
```
