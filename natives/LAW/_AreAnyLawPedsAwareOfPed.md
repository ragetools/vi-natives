---
ns: LAW
confidence: rage.tools estimate low
---
## _ARE_ANY_LAW_PEDS_AWARE_OF_PED

```c
// 0xCCDE4ED762A365A5
BOOL _ARE_ANY_LAW_PEDS_AWARE_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82AF0",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_ARE_ANY_LAW_PEDS_AWARE_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed) -> bool: FUN_1403f1440(ped, out, 1) > 0, a search over table 0x149999c80 (up to 0x6c entries); follows the earlier estimate; sorts before 0x6FD1 and ARE_WITNESSES_ACTIVE"
}
```
