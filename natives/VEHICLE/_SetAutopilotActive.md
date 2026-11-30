---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_AUTOPILOT_ACTIVE

```c
// 0xBA00E44BE991C666
void _SET_AUTOPILOT_ACTIVE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E440",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bool) -> driver AI 0x30011 (144e24670): when bit 24 of +0x130 is set, byte +0xbc of 1456dcb60(+0x200) = bool, the byte 0xF15B520E5BC58EDA (_GET_AUTOPILOT_ACTIVE) returns; robbergetvehicle calls this with 1 whenever that getter is false; noun follows the getter; bracket SET_ANIMAL_MOOD..SET_BIKE_ON_STAND"
}
```
