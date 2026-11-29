---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_PED_PERSCHAR_OF_TYPE

```c
// 0xC4A66B60B1AB2291
BOOL _IS_PED_PERSCHAR_OF_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E835F0",
 "calls": 50,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_PED_PERSCHAR_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, short id) -> bool: FUN_143eb83c0 rejects -1, validates the id with FUN_141aab2b0, then FUN_145ccc070(ped, id); scripts pass the player ped or _GET_PERSCHAR_PED_INDEX; follows the earlier estimate"
}
```
