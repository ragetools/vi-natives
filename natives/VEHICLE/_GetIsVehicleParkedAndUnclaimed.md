---
ns: VEHICLE
aliases: ["_GET_IS_VEHICLE_IDLE"]
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_PARKED_AND_UNCLAIMED

```c
// 0x55884961C95B8932
BOOL _GET_IS_VEHICLE_PARKED_AND_UNCLAIMED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83A80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_PARKED_AND_UNCLAIMED",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 144eb34d0 flags +0x10: true when bit1 or bit3 (the 0x37092468 test) is set and bit4 is clear; a gamemodes availability check ORs it with _IS_CAR_ENTRY_ENABLED. Must sort before the plain PARKED name."
}
```
