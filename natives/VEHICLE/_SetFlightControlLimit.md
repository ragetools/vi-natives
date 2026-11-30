---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FLIGHT_CONTROL_LIMIT

```c
// 0x975A19DEEE7F7124
void _SET_FLIGHT_CONTROL_LIMIT(Vehicle p0, float p1);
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
 "estimate_evidence": "Vehicle component 145057780 (shared with SET_AIRCRAFT_PILOT_SKILL_NOISE_SCALAR) float +0x338 = value; only call passes 30.0 with 0xDC7C(0.9) on the airport heist vehicle; field meaning unread."
}
```
