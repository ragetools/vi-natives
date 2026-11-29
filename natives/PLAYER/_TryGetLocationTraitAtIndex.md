---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TRAIT_AT_INDEX

```c
// 0x452DF102B925F743
BOOL _TRY_GET_LOCATION_TRAIT_AT_INDEX(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509FB0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_TRAIT_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, index, int* out) -> bool via FUN_14450dc20: FUN_142b31d00(store, &tmp, id) copies an int array, out = tmp[index] when in range; bounded by 0x62AEE2205EAFFC15(id) (a GET_NUM_ count); the script collects every element into a set"
}
```
