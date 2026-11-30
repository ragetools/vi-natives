---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LAW_IGNORE_VEHICLE

```c
// 0xA8021EF79500BB16
void _SET_LAW_IGNORE_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90190",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LAW_IGNORE_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool) -> component 0x30011 (144e24670) flags +0x14 bit10, notify 0x2a; paired with 0x9C07 in waypoint-driven heist vehicles (0x3E3771A3, airportheistdrone); noun guessed"
}
```
