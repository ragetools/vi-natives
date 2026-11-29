---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PROFILE_HASH_FOR_PED

```c
// 0x047A20AA90AD25A6
BOOL _SET_PROFILE_HASH_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDB2C0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SET_PROFILE_HASH_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> bool: ped component 0x20 (FUN_144eda820), FUN_142964d80 validates the hash in table DAT_14ab567b8/c0 (FUN_1414739b0) and stores it at comp+0x314, returns success; called on tagged peds with hashes such as 0xF6DCE81E/0x8BCE06CA; noun unknown; bracket _SET_PLAYER_GREET_DISABLED_FOR_PED < x < SET_RAGDOLL_BLOCKING_FLAGS"
}
```
