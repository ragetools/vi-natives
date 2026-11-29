---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CAN_PED_TAKE_DAMAGE_TYPE

```c
// 0x97A08EC5E58CA267
void _SET_CAN_PED_TAKE_DAMAGE_TYPE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDD2D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_CAN_PED_TAKE_DAMAGE_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,int bit,bool): FUN_144bdd660 -> damage-modifier record +0x1c4 + (bit>>5)*4 bit (bit&31) set or cleared; one call (7,1) followed by 0x84A3(ped,0x2971702F) in the arcade survivor game; bracket 0x88C1 < x < _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER; meaning a guess"
}
```
