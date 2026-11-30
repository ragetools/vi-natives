---
ns: PERSCHAR
aliases: ["_GET_PERSCHAR_SCRIPT_ACTIVITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PERSCHAR_TYPE

```c
// 0x383FE10E9DA2DA5C
int _GET_PERSCHAR_TYPE(int perscharHash);
```

## Parameters
* **perscharHash**:

## Return value

## Research
```json
{
 "rva": "0x04BCE180",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Hash-map lookup of persistent character info by hash, returns int at +0x1c; used twice beside _GET_PERSCHAR_SCHEDULE as state fields. | third blind reading agrees: _GET_PERSCHAR_TYPE"
}
```
