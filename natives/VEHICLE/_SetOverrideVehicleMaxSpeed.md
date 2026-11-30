---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_OVERRIDE_VEHICLE_MAX_SPEED

```c
// 0xA647587907CCC565
void _SET_OVERRIDE_VEHICLE_MAX_SPEED(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C3B0",
 "calls": 49,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(veh,float speed): comp 144db7a10 -> 143d52950: for land/boat types (+0xfa mask 0x718d) converts speed*100/base max (1453816e0) - 100, clamped [-99,100], into the top-speed modifier 143d52930; literals are speeds 3..100; SET_VEHICLE_MAX_SPEED is taken elsewhere"
}
```
