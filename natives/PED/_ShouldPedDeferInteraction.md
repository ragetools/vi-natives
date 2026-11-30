---
ns: PED
confidence: rage.tools estimate low
---
## _SHOULD_PED_DEFER_INTERACTION

```c
// 0x62F1DE37E51C3AF3
BOOL _SHOULD_PED_DEFER_INTERACTION(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDBF40",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SHOULD_PED_DEFER_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1421444b0: ped component 0x10 (FUN_144fc0590); true when byte +0x247 is set, or when the argument is set and +0x248 is. Scripts test it (arg 1) on the player and partner to refuse starting an interaction."
}
```
