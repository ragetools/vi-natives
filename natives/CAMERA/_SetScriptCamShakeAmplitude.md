---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPT_CAM_SHAKE_AMPLITUDE

```c
// 0xCD53FC8437702511
void _SET_SCRIPT_CAM_SHAKE_AMPLITUDE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD8860",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float): 0x143cdcdc0 calls 0x144166cd0(director +0x244, +0x248, amp), the helper SET_GAMEPLAY_CAM_SHAKE_AMPLITUDE uses, but on the script-camera director 0x144ee7630 (the one DFA4/3F74 validate cam indices against); bracket SET_PED_TARGET_LOSS_RESPONSE..SHAKE_CAM, before 3F74"
}
```
