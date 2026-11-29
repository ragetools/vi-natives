---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _SET_SWITCH_TARGET_POS_AND_HEADING

```c
// 0x288922A148E0F895
void _SET_SWITCH_TARGET_POS_AND_HEADING(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462AE0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vector, float heading): during a switch calls 14265c310(null, pos, heading), the same destination update as 0xD152; PED < POS keeps the order"
}
```
