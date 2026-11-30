---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CONCEAL_PED_WEAPON

```c
// 0x4EE5B0CDE747CC22
void _CONCEAL_PED_WEAPON(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7FE90",
 "calls": 116,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "WEAPON::_CONCEAL_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped weapon component (1450e1520) -> 141a899a0 issues a weapon-state request {bool ? 0 : 2, 3}; paths shared with _MAKE_PED_DROP_ALL_WEAPONS/MAKE_PED_DROP_WEAPON; scripts call (ped,0) when the current weapon is usable on parachute, 116 sites."
}
```
