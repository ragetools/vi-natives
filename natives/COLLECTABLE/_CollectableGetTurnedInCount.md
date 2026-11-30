---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_GET_NUM_TURNED_IN"]
confidence: rage.tools exe-ghidra-consensus
---
## _COLLECTABLE_GET_TURNED_IN_COUNT

```c
// 0x2BB9115365FC0DD5
int _COLLECTABLE_GET_TURNED_IN_COUNT(Hash collectable);
```

## Parameters
* **collectable**:

## Return value

## Research
```json
{
 "rva": "0x03CCF440",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Resolves the collectable record via the shared COLLECTABLE lookup (26 users) and returns its vtable+0x28 int; script tests result > 0. Sorts after _COLLECTABLE_GET_TIME_FOUND, so GET_NUM_TURNED_IN cannot hold; count noun kept. | blind second reading: _COLLECTABLE_GET_TURNED_IN_COUNT"
}
```
