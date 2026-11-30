---
ns: VEHICLE
aliases: ["_SET_VEHICLE_ACTION_CALLBACKS"]
confidence: rage.tools estimate low
---
## _UPDATE_VEHICLE_EVENT_CALLBACKS

```c
// 0x1D9249664F42B3DC
void _UPDATE_VEHICLE_EVENT_CALLBACKS(Vehicle p0, Any p1, Any p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03826B40",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_UPDATE_VEHICLE_EVENT_CALLBACKS",
 "estimate_confidence": "low",
 "estimate_evidence": "Same +0x10a0 manager as 0x6FB8/0x128F; 145a82370 stores three script delegates (cleared when 0). shared.cs passes three member functions, and (0,0,0) to unregister before zeroing the vehicle field."
}
```
