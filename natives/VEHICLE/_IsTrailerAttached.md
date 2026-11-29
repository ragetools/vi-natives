---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_TRAILER_ATTACHED

```c
// 0x1595C752D7F33290
BOOL _IS_TRAILER_ATTACHED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89A80",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_TRAILER_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> attachment component 144dc3fe0 parent +0x40 != 0; scripts call it on the trailer after IS_VEHICLE_ATTACHED_TO_TRAILER(cab); between IS_THIS_MODEL_A_TRAIN and IS_TURRET_SEAT"
}
```
