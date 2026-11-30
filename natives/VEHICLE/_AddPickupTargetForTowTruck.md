---
ns: VEHICLE
aliases: ["_ADD_ATTACHMENT_EXCLUSION_FOR_VEHICLE"]
confidence: rage.tools estimate low
---
## _ADD_PICKUP_TARGET_FOR_TOW_TRUCK

```c
// 0xB32331A3C746CB20
void _ADD_PICKUP_TARGET_FOR_TOW_TRUCK(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E490",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_PICKUP_TARGET_FOR_TOW_TRUCK",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, vehicle): on the first vehicle's attachment component (144e4f2e0) tow arm +0xd8 (flag +0x121 bit 2, as _VEHICLE_IS_TOW_TRUCK) appends the second vehicle's pool handle to the array +0x290 (count +0x28c); purpose of the list guessed"
}
```
