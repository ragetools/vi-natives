---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_OBJECT_ITEM_ID

```c
// 0xD74DEAB640ACE9DC
Any _GET_OBJECT_ITEM_ID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF220",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1444f58d0: dynamic entity -> FUN_142ffa470 looks the entity up in the world-item registry (shared with TASK_CARRIABLE, _GET_ENTITY_ITEM_USE_COUNT) and returns the record's 64-bit id +0x20, 0 when none; shared.cs uses it as a map key. | third blind reading agrees: _GET_OBJECT_ITEM_ID"
}
```
