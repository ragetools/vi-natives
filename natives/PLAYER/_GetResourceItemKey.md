---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RESOURCE_ITEM_KEY

```c
// 0x7BD20023EF9828A2
Entity _GET_RESOURCE_ITEM_KEY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04501A30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_RESOURCE_ITEM_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, key, index) -> 2 cells: FUN_1445168a0 takes the same FUN_142b325d0 record, bounds index < +4 and returns entry index of the +8 array (stride 0x18): qword +0x10, dword +0xc, type 4; zero when out of range"
}
```
