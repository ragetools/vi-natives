---
ns: TASK
aliases: ["TASK_CLEAR_LAST_TASK"]
confidence: rage.tools estimate low
---
## _TASK_CLEAR_LAST_TASK

```c
// 0x868B9264EC2C9BAA
void _TASK_CLEAR_LAST_TASK();
```

## Research
```json
{
 "rva": "0x044BD260",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "TASK::_TASK_CLEAR_LAST_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "allocates an 8-byte command object (vtable 146197f70) and pushes it onto the deferred command queue shared with CLOSE_PATROL_ROUTE; purpose of the command not read; one call in a shared.cs clean-up method"
}
```
