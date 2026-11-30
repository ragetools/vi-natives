---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_RANDOM_VEHICLE_WANDER_ENABLED

```c
// 0x92D2F165D48A28BA
void _SET_RANDOM_VEHICLE_WANDER_ENABLED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91020",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_RANDOM_VEHICLE_WANDER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): adds vehicle component 0x30023 when enabling, sets its +0x10 bit0 and driver flags component bit 23 (notify 0x37); scripts set 1 right after TASK_VEHICLE_DRIVE_WANDER and 0 when the driver takes over; noun is a guess"
}
```
