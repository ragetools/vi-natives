---
ns: MISC
confidence: rage.tools estimate low
---
## _RESOLVE_OUTFIT_COLLECTION_FROM_PED

```c
// 0x18BF4B8DCC2DA693
int _RESOLVE_OUTFIT_COLLECTION_FROM_PED(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8FC80",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_RESOLVE_OUTFIT_COLLECTION_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flags, hash array) -> int: 143e97020 resolves the CPed, de-duplicates the array's hashes and calls 1427c65e0(&out, ped, flags, list), which reads the ped's appearance component (1450a16e0) and builds a result id; scripts pass flags 3 or 3|64 and a list, and hand the id to a callback with a perschar hash and to 0xCF585BE8C3E5AD49(inventory id, id, delegate); must sort between "
}
```
