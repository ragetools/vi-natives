---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _SET_SWITCH_TARGET_PED

```c
// 0xD15286CB50E94803
void _SET_SWITCH_TARGET_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462A80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped): only during a switch (1451ed070), takes the ped's position (144dc3790) and heading (atan2 of +0x44/+0x54) and calls 14265c310(ped, pos, heading), which updates the destination in switch states 1 and 4 (0x1476d4a40); twin of 0x2889; bracket SET_ST..SHUTDOWN_LOADING_SCREEN"
}
```
