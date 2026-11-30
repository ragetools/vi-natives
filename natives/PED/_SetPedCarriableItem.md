---
ns: PED
aliases: ["_SET_USABLE_ITEM_ON_ENTITY"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_CARRIABLE_ITEM

```c
// 0x489EE2373C24DB9B
void _SET_PED_CARRIABLE_ITEM(Entity p0, Hash item);
```

## Parameters
* **p0**:
* **item**:

## Research
```json
{
 "rva": "0x03C16B80",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "1458ce420: definition looked up by hash in table DAT_14a02e2c8 (shared with TASK_CARRIABLE) stored at component +0xa90 and refreshed by 14194ede0 (shared with SET_LOOTING_FLAG); scripts set it with _SET_ENTITY_CARRYING_FLAG/SET_LOOTING_FLAG, 0 to reset | blind second reading: _SET_PED_CARRIABLE_ITEM"
}
```
