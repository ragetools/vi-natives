---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ADD_CHILD_GOAL_CONTEXT

```c
// 0xB08642659114809D
void _ADD_CHILD_GOAL_CONTEXT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C04490",
 "calls": 1180,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "family fixed by shipped ACTIVATE_GOAL_CONTEXT (A2BD, 3c04220) and DEACTIVATE_GOAL_CONTEXT (EB6E): (parent, child, priority) with parent != child inserts [child, priority] in the parent's list of DAT_147bc5d30/38 (keeps the max priority) and, when the parent is active, activates the child and runs its callbacks (FUN_142a1ef10); scripts link 2-3 children then call ACTIVATE_GOAL_CONTEXT(parent); pair"
}
```
