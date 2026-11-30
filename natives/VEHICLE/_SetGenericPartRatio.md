---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_GENERIC_PART_RATIO

```c
// 0xA44FA5AF6C1D21B8
void _SET_GENERIC_PART_RATIO(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_GENERIC_PART_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle,float): only if archetype +0x413 bit 0x20; walks the articulated-part list (digger arm/forklift-shared) and drives each idle part to ratio in [0,1] between its limits, out of range resets them; one call with 0 beside SET_BOAT_ANCHOR."
}
```
