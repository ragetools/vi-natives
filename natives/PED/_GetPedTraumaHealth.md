---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_TRAUMA_HEALTH

```c
// 0x6FC6758E4241EB7C
float _GET_PED_TRAUMA_HEALTH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDA20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_TRAUMA_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_140fe08b0(ped, &cur, &max, 6): current value of health-component (FUN_144db7b80 +0x20) pool 6; scripts test > 0; which pool 6 is is a guess",
 "scripthook_vi_guess": "GET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
