---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FLIGHT_CONTROL_SCALE

```c
// 0xDC7C7DA891F2910A
void _SET_FLIGHT_CONTROL_SCALE(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C2A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FLIGHT_CONTROL_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same vehicle component as 0x975A (aircraft AI/pilot), float +0x340 = value; only call passes 0.9 right after 0x975A(veh, 30.0); field meaning unread."
}
```
