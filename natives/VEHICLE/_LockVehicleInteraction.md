---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _LOCK_VEHICLE_INTERACTION

```c
// 0x2B04D92D74EB602D
void _LOCK_VEHICLE_INTERACTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8BAF0",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_LOCK_VEHICLE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,bool): 145ad67f0 -> 14121dde0 on vehicle comp 0xC (144ec2d10): sets property 0xA20456F1=bool and 0x2071354C=0x33 via 145299a50, re-syncs comp 0x1E +0x4e9; sibling 0x7B979FB614C5499E sets the same property with 0x32; set to 1 with SET_VEHICLE_DOORS_LOCKED / SET_VEHICLE_NOT_STEALABLE_AMBIENTLY, reset to 0 on release; meaning of the property not resolved"
}
```
