---
ns: TASK
confidence: rage.tools estimate low
---
## _REMOVE_TASK_CARRIABLE

```c
// 0x754907DB6142CB6A
void _REMOVE_TASK_CARRIABLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C21C0",
 "calls": 61,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_REMOVE_TASK_CARRIABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f1f30(entity): CDynamicEntity -> FUN_145d27df0(e,0) sets +0x7fa bits and aborts a task; reaches the function MAKE_OBJECT_NOT_CARRIABLE/DETACH_CARRIABLE_ENTITY use; scripts call it on props not attached"
}
```
