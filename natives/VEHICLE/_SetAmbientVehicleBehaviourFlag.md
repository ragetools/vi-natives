---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_AMBIENT_VEHICLE_BEHAVIOUR_FLAG

```c
// 0x9329D1192BF3BB2D
void _SET_AMBIENT_VEHICLE_BEHAVIOUR_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E110",
 "calls": 201,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_AMBIENT_VEHICLE_BEHAVIOUR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bit) sets the bit in the +4 set of FUN_141755d40 and in driver-AI component 0x30011; 0xAA47986C sets the +8 set; sorts SET_ALLOW_VEHICLE_EXPLODES_ON_CONTACT..SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME; no list name fits"
}
```
