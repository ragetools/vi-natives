---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_RECEIVED_DAMAGE_SCALE_FOR_PED

```c
// 0x76C62781469099DD
void _RESET_RECEIVED_DAMAGE_SCALE_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5410",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_RECEIVED_DAMAGE_SCALE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be4290: per-ped damage-modifier record (144bdd700: component 144eda820 +0x110, the record GET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER +0x8 and _RESET_TOTAL_PED_DAMAGE_FROM_AI +0x0 use) +0x20 = 1.0; called after SET_PED_ACCURACY on hostile peds; bracket RESET_PERSCHAR_SCHEDULE..0xFE4B forces RESET_[P-T]"
}
```
