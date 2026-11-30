---
ns: COLLECTABLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_CATEGORY_GET_NUM_COLLECTED

```c
// 0x750584A25925483D
int _COLLECTABLE_CATEGORY_GET_NUM_COLLECTED(int category);
```

## Parameters
* **category**:

## Return value

## Research
```json
{
 "rva": "0x03CCEB00",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "141227f30 finds the category (shared with _COLLECTABLE_CATEGORY_HAS_ITEM) and returns its vfunc +0xc8 count; gamemodes divides it by the required total for a 0..1 progress and tests >= total. | third blind reading agrees: _COLLECTABLE_CATEGORY_GET_NUM_COLLECTED"
}
```
