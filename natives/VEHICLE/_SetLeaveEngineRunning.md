---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LEAVE_ENGINE_RUNNING

```c
// 0xE80895E54AD301C5
void _SET_LEAVE_ENGINE_RUNNING(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (vehicle, bool) -> driver AI 0x30011 +0x14 bit 26 with notification 0x3a (the flag set _SET_LAW_IGNORE_VEHICLE uses at bit 10 / 0x2a); dealershiptheft calls (veh, 1) right before SET_VEHICLE_ENGINE_ON; the model's estimate"
}
```
