---
ns: PED
aliases: ["SET_PED_UPPER_BODY_DAMAGE_ONLY"]
confidence: rage.tools estimate low
---
## _SET_PED_TREAT_AS_CLIMBABLE

```c
// 0xAA6EFD3E734DAAC3
void _SET_PED_TREAT_AS_CLIMBABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA8E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TREAT_AS_CLIMBABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144be0090 -> ped component FUN_1450f21c0 -> FUN_142d761e0(comp,b); one call (discoverables, 1); bracket _SET_PED_TARGET_ACTION_DISABLE_FLAGS < x < SET_PED_USING_ACTION_MODE; the earlier model word, not verified",
 "scripthook_vi_guess": "SET_PED_UPPER_BODY_DAMAGE_ONLY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
