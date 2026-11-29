---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DOES_VEHICLE_HAVE_ANY_TAG

```c
// 0x1A15286F2D390FFA
BOOL _DOES_VEHICLE_HAVE_ANY_TAG(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A80E20",
 "calls": 328,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_DOES_VEHICLE_HAVE_ANY_TAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash array) -> bool: FUN_14213d4d0 tests each hash in the set +0x680 of vehicle component FUN_144db6340; sits just before DOES_VEHICLE_HAVE_ROOF; no new evidence for what the set holds"
}
```
