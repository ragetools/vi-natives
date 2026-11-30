---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_AVAILABLE_ITEM_INTERACTION

```c
// 0x3675FB4DB9B0380F
Hash _GET_AVAILABLE_ITEM_INTERACTION(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BE4F0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_1444f63c0 builds an item-interaction query (handle -1, flags 1) with the two ints for the ped and runs the selector shared with _START_ITEM_INTERACTION/CAN_START_ITEM_INTERACTION; returns the chosen interaction id, 0 when none. | third blind reading agrees: _GET_AVAILABLE_ITEM_INTERACTION"
}
```
