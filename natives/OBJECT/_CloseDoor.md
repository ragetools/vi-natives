---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _CLOSE_DOOR

```c
// 0xA1F27C0D57E673AA
void _CLOSE_DOOR(Any p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCE670",
 "calls": 489,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "0x145dad990 -> 0x14135fea0 = VXORPS XMM1,XMM1 then JMP 0x1405e8200, the core of shipped _SET_DOOR_OPEN_RATIO (clamp, target +0xEE/+0xF0, mode 2) with ratio 0.0 and the same (bool, int) tail; scripts call it on doors where IS_DOOR_CLOSED is false; handler 0x3cce670 lies after _CLEAR_LOCATION_FLAG (0x3cce580) and before _COLLECTABLE_* / COUNT_PEDS_IN_COMBAT_*, where CLOSE_ sorts and the first-pass _"
}
```
