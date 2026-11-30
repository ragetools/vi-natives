---
ns: COLLECTABLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_GET_DATA_STRING

```c
// 0x6B68A1623F0CEE1E
BOOL _COLLECTABLE_GET_DATA_STRING(Hash collectable, Hash key, Any* outValue);
```

## Parameters
* **collectable**:
* **key**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x03CCF100",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143ce9f00 finds the collectable's data attribute and reads a 4-byte value through vfunc +0x48; scripts treat 0 as absent. Item twin of 0xE1799D7D31B0497C; sits between _COLLECTABLE_GET_DATA_INT and _COLLECTABLE_GET_DATA_VECTOR. | third blind reading agrees: _COLLECTABLE_GET_DATA_STRING"
}
```
