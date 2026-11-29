---
ns: PED
confidence: rage.tools estimate low
---
## _IS_MUDDY

```c
// 0x20FE5344A5BD5052
BOOL _IS_MUDDY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCFA60",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_MUDDY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_14062d8e0: same weighted damage-decal count as 0xE63EAC6E775AA9B4 with flags 0x14/0x24/0x44 (decal kind 4) against threshold DAT_14aaf40c4; checked with the other two appearance tests on the player before conversations; kind 4 = dirt or mud is a guess"
}
```
