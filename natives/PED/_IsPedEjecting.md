---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_EJECTING

```c
// 0x4A3A181499F79EF6
BOOL _IS_PED_EJECTING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0260",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_EJECTING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component FUN_14528ee90 query FUN_142dbe800(+8, +0x240); one call in a plane stunt script; earlier estimate",
 "scripthook_vi_guess": "IS_PED_DUCKING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
