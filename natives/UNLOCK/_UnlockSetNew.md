---
ns: UNLOCK
confidence: rage.tools exe-behaviour-medium
---
## _UNLOCK_SET_NEW

```c
// 0x8BC6A2173E689D38
void _UNLOCK_SET_NEW(int p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CB9D0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(unlockHash, bool, unused) -> 1444d24a0: unlock manager DAT_14a922f90, validity 1415003e0, 142b26520 checks flag 0x80 and adds/removes the hash in the map at +0x70; scripts call it with 0 right after _UNLOCK_IS_NEW returns true (mark seen) and with 1 elsewhere; RDR2 UNLOCK_SET_UNLOCKED/UNLOCK_SET_VISIBLE vocabulary; bracket UNLOCK_MINIMAP_ANGLE..UPDATE_"
}
```
