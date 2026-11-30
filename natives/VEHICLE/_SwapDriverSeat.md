---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SWAP_DRIVER_SEAT

```c
// 0x7582F73F5741F1F4
void _SWAP_DRIVER_SEAT(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF9BF0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144c02590: vehicle seat component +0x40 driving seat and the other front seat (-1/0), both occupied (144db6390, 14385e4e0) -> builds two tasks from pool DAT_14ab56668 (1416fc2c0); scripts call it when the passenger takes over the plane (with 1A52/6CAB); sorts between _STOP_SCRIPTED_PED_AMBIENT_SPEECH and TAKE_OWNERSHIP_OF_ANIM_SCENE"
}
```
