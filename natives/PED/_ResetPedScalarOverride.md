---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_SCALAR_OVERRIDE

```c
// 0x102CF7460E47B459
void _RESET_PED_SCALAR_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04469FD0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_SCALAR_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446baf0: ped component slot 0x39 (14100fa50); 14296f000 writes +0x12c = 1.0 and clears bit0 of +0x130; the setter twin 0x58A5FA329C21404B (14296eff0) writes the float and sets the bit, scripts pass -1.0",
 "scripthook_vi_guess": "SET_AI_WEAPON_DAMAGE_MODIFIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
