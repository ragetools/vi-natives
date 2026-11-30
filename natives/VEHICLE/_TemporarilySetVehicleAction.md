---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TEMPORARILY_SET_VEHICLE_ACTION

```c
// 0xCFA56EAFB3B46504
void _TEMPORARILY_SET_VEHICLE_ACTION(Vehicle p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CB2A0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_TEMPORARILY_SET_VEHICLE_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Unless the vehicle intelligence already runs task 0x239, allocates that vehicle task with params {action 0x26, duration ms, 7} and the bool; scripts pass 2000/3000 ms"
}
```
