---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DELETE_GOAL_CONTEXT_CALLBACKS

```c
// 0xAC78197D136FD94B
void _DELETE_GOAL_CONTEXT_CALLBACKS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C070E0",
 "calls": 195,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(context) erases the context's entry from DAT_147bc5d40/48, the callback table 074E fills and the core of ACTIVATE_GOAL_CONTEXT (142a20210) reads; cleanup calls it after 9868(parent, child) on the same ids; bracket DELETE_ENTITY..DESTROY_TRACKED_POINT means DE[L-S]: DELETE_ chosen, DESTROY_GOAL_CONTEXT_ would also fit (the verb is the open detail)"
}
```
