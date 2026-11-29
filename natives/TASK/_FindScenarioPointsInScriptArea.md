---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _FIND_SCENARIO_POINTS_IN_SCRIPT_AREA

```c
// 0x654F5B4D56EE660C
void _FIND_SCENARIO_POINTS_IN_SCRIPT_AREA(int p0, Any* p1, unsigned int p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x0445D820",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(area id, &array, scenario type hash, bool, -, -, bool): 1444869e0 resolves a script area (144f1f810), gathers points from registry DAT_14ab5d000 near the area centre (vfunc +0x20, 14057b070), keeps those passing the area point test (vfunc +0x40) and of type +0x4c == hash (1404a56a0), fills the array; twin of D0C8 (volume); after FIND_SCENARIO_OF_TYPE_HASH"
}
```
