---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_ATTACHMENT_CHECK_FOR_VEHICLE

```c
// 0xE620810A20AB3B7E
void _ADD_ATTACHMENT_CHECK_FOR_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E430",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_ATTACHMENT_CHECK_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle): when the vehicle has an ECS component of kind 0x40000 (144fe33d0) runs 143884a50, a query of type 4 with two callbacks (140fdd450); called after vehicle-damage native 0xF4CDF374E3EB9E69 with hash 0x659DA09B; words guessed"
}
```
