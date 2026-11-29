---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_SPECIAL_ABILITY_BOOST_ACTIVE

```c
// 0x21568C7116B0B85B
void _SET_PLAYER_SPECIAL_ABILITY_BOOST_ACTIVE(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045082A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_SPECIAL_ABILITY_BOOST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, bool on, bool silent) -> FUN_1445103c0: special-ability component FUN_141248370 +0x70 slot types 2/9; off removes modifiers of type 0xC (FUN_1430264b0(x,0xc)), on re-applies the ped's type-0xC entries (FUN_140808c10); then FUN_1433322d0(2,on) and FUN_1444fb890(3,on,silent) (flag DAT_149e24bc3). One of a trio with 0xB47AFE1F79A7F3AB (kind 0 = health, damage component, sor"
}
```
