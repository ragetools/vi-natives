---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_STATE_BIT_SET

```c
// 0x2FB2FA06BE5442A1
BOOL _GET_IS_VEHICLE_STATE_BIT_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83B40",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_STATE_BIT_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> component 144eb34d0 flags +0x10 bit 7; scripts use \"0x3709 and not this\" and \"_IS_VEHICLE_GOING_BACKWARDS and not this\" before disabling vehicle controls; meaning open"
}
```
