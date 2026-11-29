---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_REWARD_FOR_TYPE

```c
// 0xF591D61635435CB3
int _COLLECTABLE_GET_REWARD_FOR_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCF2E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_REWARD_FOR_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (collectable, hash) -> int: record vfunc +0x48 (bool) then vfunc +0x50(&out, hash); the one call passes a hash read from the collectable's data (key 0x9E1CD88E, enum type 30535) and hands the result to a reward/notification struct; noun a guess, bracket _COLLECTABLE_GET_NUM_FOUND..COLLECTABLE_GET_SUBCATEGORY"
}
```
