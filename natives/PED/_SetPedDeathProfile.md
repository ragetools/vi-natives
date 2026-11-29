---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_DEATH_PROFILE

```c
// 0x762C1D88D60CAC6E
void _SET_PED_DEATH_PROFILE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8830",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DEATH_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): FUN_144be17a0 -> incapacitation component 0x15 (FUN_145049640, added via FUN_14052a0c0 when missing) +0x528 = hash, accepted only when FUN_143bb5870 finds it in the 0xd8-byte record table DAT_14929a660 (0 clears); scripts pass \"player\" 0x6F0783F5 / 0x683AE888 beside _SET_TOTAL_PED_DAMAGE_FROM_AI; bracket _SET_PED_DAMAGE_RULE < x < SET_PED_DENSITY_MULTIPLIER_THIS_FRAME"
}
```
