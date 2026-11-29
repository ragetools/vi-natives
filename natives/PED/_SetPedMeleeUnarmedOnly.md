---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_UNARMED_ONLY

```c
// 0x00B9ADCF9CDA1D8F
void _SET_PED_MELEE_UNARMED_ONLY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9D90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MELEE_UNARMED_ONLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144be0610: true get-or-creates the component FUN_1458a9110(DAT_14ab56e30, ped) and sets +0x10da9 bit 2, false clears it on FUN_144eda700's; both notify FUN_140a7c530(comp,4,b); bracket _SET_PED_MELEE_ACTION < x < SET_PED_MIN_MOVE_BLEND_RATIO; the earlier model word"
}
```
