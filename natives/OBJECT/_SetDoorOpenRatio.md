---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _SET_DOOR_OPEN_RATIO

```c
// 0xD86113579EC79365
void _SET_DOOR_OPEN_RATIO(Any p0, float p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD6E50",
 "calls": 781,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "door lookup then FUN_1405e8200: clamps ratio to [-1,1], writes half target +0xEE/+0xF0, mode byte +0x100 = 2, +0x101 = last arg, drives the door object or sets current +0xEA; args (door, ratio, bool, int) like GTA V DOOR_SYSTEM_SET_OPEN_RATIO; modes 3/4/6 are sibling handlers 63A4/7474/3A20 sorting after it"
}
```
