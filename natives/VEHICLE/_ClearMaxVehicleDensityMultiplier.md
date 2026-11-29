---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_MAX_VEHICLE_DENSITY_MULTIPLIER

```c
// 0xEDDCDDDD92A5C845
void _CLEAR_MAX_VEHICLE_DENSITY_MULTIPLIER();
```

## Research
```json
{
 "rva": "0x04A7FB90",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_MAX_VEHICLE_DENSITY_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 143109210(1.0) writes DAT_14a4a7d24, the cap in 144f566a0 = min(d20*d30*d10, d24) * d3c; the same global is written by CLEAR_VEHICLE_GENERATOR_AREA_OF_INTEREST and by 0x5500241FDEFFE663 (just before SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME); between CLEAR_LAST_DRIVEN_VEHICLE and CLEAR_PED_LAST_WEAPON_DAMAGE"
}
```
