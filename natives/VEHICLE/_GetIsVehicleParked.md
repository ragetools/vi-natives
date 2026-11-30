---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_PARKED

```c
// 0x37092468DD860B52
BOOL _GET_IS_VEHICLE_PARKED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83AE0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_PARKED",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 144eb34d0 flags +0x10: true when bit1 set, else bit3; scripts use it with !IS_VEHICLE_STOPPED and to advance decorator states on a tagged vehicle; meaning of the bits guessed."
}
```
