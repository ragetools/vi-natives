---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENABLE_BUDDY_MODE

```c
// 0xBF113FA5B6CEF325
void _SET_ENABLE_BUDDY_MODE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6A30",
 "calls": 58,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,bool): component FUN_1407ba8d0 -> FUN_1439a74a0 toggles +0x688 bit0 and adds (FUN_1401abe80) or removes (FUN_1437eb750) the entity tag 0x2C9C4E99 \"buddy\"; bracket SET_ENABLE_BOUND_ANKLES < x < SET_ENABLE_HANDCUFFS fits SET_ENABLE_BU.."
}
```
