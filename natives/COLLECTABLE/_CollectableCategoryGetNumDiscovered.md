---
ns: COLLECTABLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED

```c
// 0x77594609CC7DA58C
int _COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED(Hash category, int subcategory);
```

## Parameters
* **category**:
* **subcategory**:

## Return value

## Research
```json
{
 "rva": "0x03CCEB60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143cea200 finds the (category, subcategory) record with the lookup _COLLECTABLE_CATEGORY_GET_COUNT uses and returns its vfunc +0x108 count, a counter beside NUM_FOUND (+0x80) and NUM_TURNED_IN; the one script tests > 0. | third blind reading agrees: _COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED"
}
```
