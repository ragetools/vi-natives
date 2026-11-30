---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_CATEGORY_GET_DATA_64BIT_ENUM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_CATEGORY_GET_DATA_ANY

```c
// 0x2775E4827D907A69
BOOL _COLLECTABLE_CATEGORY_GET_DATA_ANY(int category, int collectable, int data_id, Any* out);
```

## Parameters
* **category**:
* **collectable**:
* **data_id**:
* **out**:

## Return value

## Research
```json
{
 "rva": "0x03CCE790",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same lookup as the other category data getters, but copies a raw 8-byte value at entry+0x10 to the out cell. Sorts before GET_DATA_ARRAY_SIZE. | third blind reading agrees: _COLLECTABLE_CATEGORY_GET_DATA_ANY"
}
```
