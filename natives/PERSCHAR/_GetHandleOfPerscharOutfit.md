---
ns: PERSCHAR
confidence: rage.tools estimate medium
---
## _GET_HANDLE_OF_PERSCHAR_OUTFIT

```c
// 0x0E21C2761D0FB0EB
int _GET_HANDLE_OF_PERSCHAR_OUTFIT(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E85A00",
 "calls": 143,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_HANDLE_OF_PERSCHAR_OUTFIT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: after GET_HASH_OF_GUID; (perschar hash, outfit hash) -> int: FUN_141143180 checks the outfit key list (FUN_142778150) and the perschar, then binary searches the perschar record's (key, value) array and returns the value, else DAT_1498f7828 (scripts test != -1); the value is a handle of the outfit collection pool read by 0x279E and 0x7022; between GET_GROUND_Z_AND_NORMAL_FOR_3D_COORD a"
}
```
