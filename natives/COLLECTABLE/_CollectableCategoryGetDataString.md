---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_CATEGORY_GET_DATA_TEXT_LABEL"]
confidence: rage.tools exe-ghidra-consensus
---
## _COLLECTABLE_CATEGORY_GET_DATA_STRING

```c
// 0xE1799D7D31B0497C
BOOL _COLLECTABLE_CATEGORY_GET_DATA_STRING(int category, int subcategory, Hash key, Any* outValue);
```

## Parameters
* **category**:
* **subcategory**:
* **key**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x03CCEA40",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "143cea2e0 finds the category attribute and reads a 4-byte value through its vfunc +0x48 into the out pointer; scripts treat 0 as absent. Category twin of 0x6B68A1623F0CEE1E; sits between GET_DATA_INT and GET_DATA_VECTOR. | blind second reading: _COLLECTABLE_CATEGORY_GET_DATA_UINT"
}
```
