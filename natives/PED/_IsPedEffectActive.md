---
ns: PED
aliases: ["_IS_PED_EJECTING"]
confidence: rage.tools estimate low
---
## _IS_PED_EFFECT_ACTIVE

```c
// 0x4A3A181499F79EF6
BOOL _IS_PED_EFFECT_ACTIVE(Ped p0);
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
 "estimate": "PED::_IS_PED_EFFECT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> component slot 0x49 (shared with CLEAR_PED_WETNESS, RESURRECT_PED, SET_CONTROL_SHAKE) float array +0x240 sized by the model's table entry; true when any value > 0; one call after setting wetness in stuntpromoterplane",
 "scripthook_vi_guess": "IS_PED_DUCKING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
