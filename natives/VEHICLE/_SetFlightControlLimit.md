---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FLIGHT_CONTROL_LIMIT

```c
// 0x975A19DEEE7F7124
void _SET_FLIGHT_CONTROL_LIMIT(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C240",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FLIGHT_CONTROL_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> component 145057780 (ECS slot +0x14) float +0x338; one call (30.0) with 0xDC7C (0.9) on the same vehicle in airportheistfinale; field meaning unread, the heli reading is the model's"
}
```
