---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_GET_DATA_64BIT_ENUM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_GET_DATA_ANY

```c
// 0xBB71524C3F619DEF
BOOL _COLLECTABLE_GET_DATA_ANY(int collectable, Hash key, Any* outValue);
```

## Parameters
* **collectable**:
* **key**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x03CCEE00",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Sibling of GET_DATA_INT/BOOL (same data-lookup callee); copies a raw 8-byte field of the found data node to the out ref, returns found. | third blind reading agrees: _COLLECTABLE_GET_DATA_ANY"
}
```
