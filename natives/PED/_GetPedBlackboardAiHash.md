---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_BLACKBOARD_AI_HASH

```c
// 0xE8C86614412E22BD
int _GET_PED_BLACKBOARD_AI_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCBB30",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_BLACKBOARD_AI_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, key) -> hash: blackboard FUN_144e6ea40/FUN_144e6e9f0, hash reader FUN_14013fb30 with scope 1<<32 (plain getters use scope 0, the SCRIPT_ ones 2<<32 via BTS 0x21); the scope word is unknown; sorts GET_PED_ATTITUDE < it < _GET_PED_BLACKBOARD_BOOL"
}
```
