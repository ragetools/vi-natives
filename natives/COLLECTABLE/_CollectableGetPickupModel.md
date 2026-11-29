---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_PICKUP_MODEL

```c
// 0x102D596C28D54642
int _COLLECTABLE_GET_PICKUP_MODEL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF280",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_PICKUP_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> int: FUN_143ce9e20 = item definition (FUN_14154f340(item,1) -> +8) field +0x44, -1 when the item is missing; result tested for membership in a hash set and passed to 0x5D521227FB0FD2B6(PLAYER_PED_ID, value, 0x949C9049, 1); co-used with REQUEST_MODEL/SET_MODEL_AS_NO_LONGER_NEEDED; what the hash names (model) rests on co-use; between COLLECTABLE_GET_NUM_FOUND and COLLE"
}
```
