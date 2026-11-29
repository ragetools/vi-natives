---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_REACTING

```c
// 0xE635BEA1F614CD7F
BOOL _IS_PED_REACTING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1470",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_REACTING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_144be72c0 several component checks (FUN_1450f21c0, FUN_1450e1ac0, +0x3c0 bit 2 list); script uses it with !IS_PED_IN_MELEE_COMBAT; earlier estimate"
}
```
