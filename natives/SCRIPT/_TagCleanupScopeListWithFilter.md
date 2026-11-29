---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_CLEANUP_SCOPE_LIST_WITH_FILTER

```c
// 0xB8EC41AD9BE24AB8
void _TAG_CLEANUP_SCOPE_LIST_WITH_FILTER(unsigned int p0, int p1, int p2, Any p3, Any p4, Any p5, Any p6);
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
 "rva": "0x04465F00",
 "calls": 24,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "7 cells (list, scope, flags, filter) -> 144478ca0 -> 141e68090, the core of 0x61E8 _TAG_CLEANUP_SCOPE_LIST, with a filter argument; scripts call (list, scope, 0, filter) for five lists then poll 0x7C57; X_WITH_FILTER < X places it right before 61E8"
}
```
