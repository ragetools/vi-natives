---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_CHASE_DISTANCE

```c
// 0x5024FE6DF99FBFD5
void _SET_PED_CHASE_DISTANCE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8610",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_CHASE_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): FUN_144be1930 -> ped component 0x20 (FUN_144eda820, the one holding the profile hash at +0x314) +0x310 = value; one script sets 10.0 on five heist-finale peds right after _SET_PED_PATH_PROFILE; bracket SET_PED_CAPSULE < x < SET_PED_CONFIG_FLAG (combat setters live in the 0x3cd7 block, so not SET_PED_COMBAT_*); noun is a guess"
}
```
