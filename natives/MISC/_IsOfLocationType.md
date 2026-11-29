---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_OF_LOCATION_TYPE

```c
// 0x2DA75B0B6ABD5FFE
BOOL _IS_OF_LOCATION_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD45C0",
 "calls": 54,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_OF_LOCATION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, hash) -> same visitor on record +8 with predicate 0x142f65e30: any item whose first dword equals the hash; hashes resolve to shops, enterprises, gym (a category or tag set of the place); sorts before IS_PED_DEFENSIVE_AREA_ACTIVE"
}
```
