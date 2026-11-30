---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ITEM_INTERACTION_TARGET_DATA

```c
// 0x5680856F01EE7C7F
BOOL _GET_ITEM_INTERACTION_TARGET_DATA(Ped p0, Any* outData);
```

## Parameters
* **p0**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x044BEF80",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1444f5af0: ped item interaction (FUN_144f3e9a0) copies its target block +0x7a0..+0x7d0 and, when valid, writes it to the script struct; the call site compares the first two cells with a stored entity. | third blind reading agrees: _GET_ITEM_INTERACTION_TARGET_ENTITY"
}
```
