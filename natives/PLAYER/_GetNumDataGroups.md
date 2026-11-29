---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_NUM_DATA_GROUPS

```c
// 0x62AEE2205EAFFC15
unsigned int _GET_NUM_DATA_GROUPS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500860",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_NUM_DATA_GROUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key) -> int: FUN_144517520 calls FUN_142b31eb0 on registry DAT_149e25720; shared.cs uses it as the count for 0x452DF102B925F743(key, i, &out); sorts last of the three registry counts before GET_NUM_MODELS_IN_POPULATION_SET"
}
```
