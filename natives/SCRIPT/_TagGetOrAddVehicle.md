---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_OR_ADD_VEHICLE

```c
// 0x50309267421BFAA2
BOOL _TAG_GET_OR_ADD_VEHICLE(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044671D0",
 "calls": 52,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, flags) -> 144473ee0 -> 142a06000: MOV [rsp+0x20],0xDD245B9C = joaat(vehicle); CALL 1429fa0f0; returns index != -1; callers then SET_PED_INTO_VEHICLE on the tagged vehicle"
}
```
