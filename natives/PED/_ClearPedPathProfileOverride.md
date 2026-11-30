---
ns: PED
aliases: ["CLEAR_PED_LAST_DAMAGE_BONE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PED_PATH_PROFILE_OVERRIDE

```c
// 0x67CE305FCA5A9DD2
void _CLEAR_PED_PATH_PROFILE_OVERRIDE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8360",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped): navigation component int +0x218 = 0 and, if +0x21C is set, rebuilds the path params from the base profile with its flag masks (builder shared with _SET_PED_PATH_PROFILE); 120 calls | blind second reading: _CLEAR_PED_PATH_PROFILE"
}
```
