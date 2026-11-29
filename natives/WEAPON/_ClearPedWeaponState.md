---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CLEAR_PED_WEAPON_STATE

```c
// 0x99C31C733F25BFC5
void _CLEAR_PED_WEAPON_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FC40",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WEAPON::_CLEAR_PED_WEAPON_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> weapon component 14520f7a0, 142da2380(+0x1f0): clears +0x40, +0x60, an entity handle +0xf0 (0x1ffff) and three -1.0 floats; called on cleanup with SET_PED_CONFIG_FLAG(98,0), 0x1C20467F01ED5D89(ped,1,1), 0xE56DFA02B0C7B1A4(ped,3,0); bracket CLEAR_PED_LAST_WEAPON_DAMAGE..CLEAR_VEHICLE_GENERATOR_AREA_OF_INTEREST"
}
```
