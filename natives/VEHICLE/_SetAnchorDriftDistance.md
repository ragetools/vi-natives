---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_ANCHOR_DRIFT_DISTANCE

```c
// 0xF226BDE7A9A50C8F
void _SET_ANCHOR_DRIFT_DISTANCE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E320",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_ANCHOR_DRIFT_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,float): boat comp 144f80af0 +0x7a0 (or 144dd0a10 +0xd0) anchor object +0x148 = value, re-anchoring (14193a2e0) if anchored; scripts pass 0 with SET_BOAT_ANCHOR(v,1) and -1.0 with SET_BOAT_ANCHOR(v,0); quantity not identified; bracket (SET_AMMO_TYPE_FOR_PED_WEAPON,SET_ANIMAL_MOOD) forces SET_AN[A-I]"
}
```
