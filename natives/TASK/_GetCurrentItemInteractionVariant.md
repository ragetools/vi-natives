---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_CURRENT_ITEM_INTERACTION_VARIANT

```c
// 0x3CC4FD795B03AF0A
int _GET_CURRENT_ITEM_INTERACTION_VARIANT(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE680",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1444f6250: ped item-interaction task 0x162 (FUN_144f3e9a0, queued or active), returns +0x550, -1 when none; scripts compare with 1 before EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE and track changes of it. | third blind reading agrees: _GET_CURRENT_ITEM_INTERACTION_ID"
}
```
