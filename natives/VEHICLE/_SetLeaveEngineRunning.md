---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LEAVE_ENGINE_RUNNING

```c
// 0xE80895E54AD301C5
void _SET_LEAVE_ENGINE_RUNNING(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A901F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LEAVE_ENGINE_RUNNING",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool) -> component 0x30011 flags +0x14 bit26, notify 0x3a (same set as 0xA802); dealershiptheft calls (veh, 1) right before SET_VEHICLE_ENGINE_ON(veh,1,1,0)"
}
```
