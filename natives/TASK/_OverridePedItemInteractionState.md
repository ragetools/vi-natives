---
ns: TASK
confidence: rage.tools estimate low
---
## _OVERRIDE_PED_ITEM_INTERACTION_STATE

```c
// 0xF121C1B254B9E9A0
void _OVERRIDE_PED_ITEM_INTERACTION_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C13D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_OVERRIDE_PED_ITEM_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f2e00(ped,int): the running item-interaction task 0x162 (FUN_140d6b730, shared with _START_ITEM_INTERACTION), its item entity, then FUN_1424b9ee0(ped,task,int); storyhubs passes a saved global then resets it to -1"
}
```
