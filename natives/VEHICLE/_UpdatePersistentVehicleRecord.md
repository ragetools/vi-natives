---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _UPDATE_PERSISTENT_VEHICLE_RECORD

```c
// 0x2D38D84FA78DE555
BOOL _UPDATE_PERSISTENT_VEHICLE_RECORD(Vehicle p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A96C00",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_UPDATE_PERSISTENT_VEHICLE_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "144a98d00: false removes the id from list DAT_14a4b9c2c (1424ef6e0); true adds it if absent and fewer than 50 exist (1424ef720), else returns false; scripts allocate a new id on failure."
}
```
