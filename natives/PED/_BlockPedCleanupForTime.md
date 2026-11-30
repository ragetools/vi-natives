---
ns: PED
aliases: ["_BLOCK_PED_AMBIENT_REACTIONS_FOR_TIME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _BLOCK_PED_CLEANUP_FOR_TIME

```c
// 0xF9F92877E2DC2C08
void _BLOCK_PED_CLEANUP_FOR_TIME(Ped p0, float seconds);
```

## Parameters
* **p0**:
* **seconds**:

## Research
```json
{
 "rva": "0x04BC6E90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ignores <=0; sets a ped timer field to now plus a random base delay plus seconds*1000; called after _SET_REMOVE_PED_NETWORKED in a ped cleanup loop with a stored duration. | third blind reading agrees: _BLOCK_PED_REMOVAL_FOR_TIME"
}
```
