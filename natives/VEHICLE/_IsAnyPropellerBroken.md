---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ANY_PROPELLER_BROKEN

```c
// 0x8753EB13DE77F4FC
BOOL _IS_ANY_PROPELLER_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88820",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_PROPELLER_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only, 143827f50 walks part array +0x30/+0x38 with the same any-broken test; the part word is a guess; between IS_ANY_PED_RAPPELLING_FROM_HELI and BA26"
}
```
