---
ns: TASK
confidence: rage.tools estimate low
---
## _HAS_SCRIPTED_TASK_FLAG

```c
// 0xEBE966D91E204ECA
BOOL _HAS_SCRIPTED_TASK_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BF960",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_HAS_SCRIPTED_TASK_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4a60(ped, mask) -> bool: ped intelligence FUN_144da10f0, FUN_1405fe450(tree +0x650), true when (task+0x2f0 & mask) == mask; bankheistfinale tests masks 32768, 512 and 65536 on a ped in one state; which task is unknown; sorts HAS_REQUESTED_CARRIABLE_CONFIG_LOADED..0x1D67"
}
```
