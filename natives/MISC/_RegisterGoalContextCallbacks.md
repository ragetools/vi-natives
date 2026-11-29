---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_GOAL_CONTEXT_CALLBACKS

```c
// 0x074EB246A5DC4D0B
void _REGISTER_GOAL_CONTEXT_CALLBACKS(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C10460",
 "calls": 235,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(context, delegate, delegate): per-thread entry keyed by context in DAT_147bc5d40/48, the table the cores of ACTIVATE_GOAL_CONTEXT (142a20210) and B086 read to run script delegates through FUN_142a1ef10; scripts call it right after B086 on the same id with two delegates; AC78 deletes the entry; bracket _REGISTER_ENTITY_EVENT_HANDLER (51AB)..REMOVE_ALL_SHOCKING_EVENTS_OF_TYPE with 3FB8 before it"
}
```
