---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_STAMINA_BOOST_ACTIVE

```c
// 0x5C7300FDB87C96D6
void _SET_PLAYER_STAMINA_BOOST_ACTIVE(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508430",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_STAMINA_BOOST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, bool on, bool silent) -> FUN_144510230: same shape as 0x21568 for kind 1: off removes modifiers of type 0xB from component FUN_1457e64b0(DAT_14ab56e30), on re-applies type-0xB entries; FUN_1433322d0(1,on), FUN_1444fb890(1,on,silent); shared.cs calls (ped,1,p), and when p is 0 _RESTORE_PED_STAMINA(ped,1.0) plus postfx, then (ped,0,p) when the effect ends; sorts after _SET"
}
```
