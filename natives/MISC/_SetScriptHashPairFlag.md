---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SCRIPT_HASH_PAIR_FLAG

```c
// 0xEEDDB7D504899937
void _SET_SCRIPT_HASH_PAIR_FLAG(Hash p0, int id, BOOL toggle);
```

## Parameters
* **p0**:
* **id**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A911C0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(hash, int, bool): 64-bit key hash<<32|id inserted into (141f903c0) or removed from (14260c2f0) the hash set 14a922eb8; scripts pass (0xDFCCDF1B, id, 1/0) and (0xB31C1BD7, id, 1); meaning of the set unknown | third blind reading agrees: _SET_SCRIPT_HASH_PAIR_ENABLED"
}
```
