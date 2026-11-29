---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ACTION_CALLBACKS

```c
// 0x1D9249664F42B3DC
void _SET_VEHICLE_ACTION_CALLBACKS(Entity p0, BOOL p1, BOOL p2, BOOL p3);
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
 "estimate": "VEHICLE::_SET_VEHICLE_ACTION_CALLBACKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, delegate, delegate, delegate): 145a82370: component 14548bea0 -> 144da6540 -> +0x10a0 +0x2b40 -> 141d0a430 stores three callbacks; shared passes (0,0,0) to clear; same manager as 128F and 6FB8; this run after _SET_VEHICLE_CONTROL_INPUT_INT is not sorted against these names"
}
```
