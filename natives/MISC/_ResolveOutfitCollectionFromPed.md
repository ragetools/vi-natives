---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESOLVE_OUTFIT_COLLECTION_FROM_PED

```c
// 0x18BF4B8DCC2DA693
int _RESOLVE_OUTFIT_COLLECTION_FROM_PED(Ped p0, int flags, Any hashes);
```

## Parameters
* **p0**:
* **flags**:
* **hashes**:

## Return value

## Research
```json
{
 "rva": "0x03E8FC80",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "resolves the ped, de-duplicates the array's hashes and calls 1427c65e0(&out, ped, flags, list) reading the ped's appearance; returns the resulting handle (0 on failure); one gamemodes call site checks it non-zero | third blind reading agrees: _RESOLVE_PED_OUTFIT_WITH_KITS"
}
```
