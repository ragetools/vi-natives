---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_CHILD_GOAL_CONTEXT

```c
// 0x98681D8AAD9781C2
void _REMOVE_CHILD_GOAL_CONTEXT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C10B60",
 "calls": 133,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(parent, child): returns if equal, removes child from the parent's list in DAT_147bc5d30/38, the list B086 (_ADD_CHILD_GOAL_CONTEXT) fills; scripts call it before shipped DEACTIVATE_GOAL_CONTEXT on the parent; bracket REMOVE_ALL_SHOCKING_EVENTS..REMOVE_DECAL fits REMOVE_CHILD_ as ADD_CHILD_ fits B086"
}
```
