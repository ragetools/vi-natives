---
ns: MISC
confidence: rage.tools estimate low
---
## _DECREASE_PLAYER_DIRT_LEVELS

```c
// 0xBC7A23E46395D471
BOOL _DECREASE_PLAYER_DIRT_LEVELS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83A50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_DECREASE_PLAYER_DIRT_LEVELS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1427ca080: record keyed by player character in table DAT_1478aba10 (0x948 B, 1427c2f60 compares 0xd058819f player_lucia), for each key of global list 1478aba78 decrements level (+4) if > arg1 and re-stamps times; call site after _GET_PED_WETNESS_AMOUNT>=0.5 for 90 s; the noun dirt is a guess; bracket CREATE_ITEMSET..DELETE_INCIDENT"
}
```
