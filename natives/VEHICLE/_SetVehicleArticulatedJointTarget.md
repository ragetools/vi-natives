---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_TARGET

```c
// 0xE385B1084ABE6B63
void _SET_VEHICLE_ARTICULATED_JOINT_TARGET(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A91DE0",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ARTICULATED_JOINT_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, axis<3, float) -> component 0x15 (14518cf60) parts list (+0x24/+0x28); for each part whose vfunc +0x40 returns type 3, entry axis (stride 0x48 at +0x20) +0x38 = float; scripts set axes 2,1,0 to 0.55/0.7/-0.8 after 0x2EC822AA99C53D68 enables them (bankheistprepcartelkidnap)"
}
```
