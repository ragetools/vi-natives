---
ns: VEHICLE
aliases: ["_IS_CAR_ENTRY_ENABLED"]
confidence: rage.tools estimate low
---
## _IS_CAR_FLAG_SET

```c
// 0x481800777FFB3580
BOOL _IS_CAR_FLAG_SET(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502A70",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_CAR_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle) -> bool: resolves the vehicle and returns byte +0x11 of a vehicle component (lookup shared with SET_BOAT_ANCHOR/_IS_BOAT_GROUNDED); garage scripts filter vehicles by it. Meaning of the byte is a guess."
}
```
