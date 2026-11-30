---
ns: PED
aliases: ["DISABLE_CINEMATIC_SLOW_MO_THIS_UPDATE"]
confidence: rage.tools estimate low
---
## _DOES_AI_PED_FLAG_SET

```c
// 0xDF8B1477D845EC92
BOOL _DOES_AI_PED_FLAG_SET(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD01D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_DOES_AI_PED_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped, gets its component by id at ped+0x9c (type 3 pool) and returns byte +0x1a24; story scripts check it on peds in combat (set -> state 2).",
 "scripthook_vi_guess": "DISABLE_CINEMATIC_SLOW_MO_THIS_UPDATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
