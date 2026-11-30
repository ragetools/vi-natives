---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ITEM_INTERACTION_ITEM_COUNT

```c
// 0x8E62ADF720093A6E
int _GET_ITEM_INTERACTION_ITEM_COUNT(Ped p0, BOOL queued);
```

## Parameters
* **p0**:
* **queued**:

## Return value

## Research
```json
{
 "rva": "0x044BED60",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1444f5e60: bool picks the queued item interaction (FUN_144f3e9a0) else task 0x162 in slots 0/1; resolves its item entity (+0x138) and returns a count field (+0x258 or +0x50); scripts compare it with GET_ITEM_INTERACTION_PROMPT_PROGRESS. | third blind reading agrees: _GET_ITEM_INTERACTION_ITEM_COUNT"
}
```
