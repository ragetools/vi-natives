---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_UPDATE_PERSCHAR_PLACEMENT

```c
// 0xCD6103EB2469194B
BOOL _POPULATION_UPDATE_PERSCHAR_PLACEMENT();
```

## Return value

## Research
```json
{
 "rva": "0x04BD39B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_UPDATE_PERSCHAR_PLACEMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: thunk 142865da0 clears DAT_14a4b9c50 +0x2b1 and runs 142865dc0 (slot test 142865950, 142864b30, 1407b7000); story000 calls it first in a cleanup that clears tasks and scenario points; must sort between 0x306A and 0x5002 (< PUSH_PED_TEMPORARY_MOOD)"
}
```
