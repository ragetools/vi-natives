---
ns: PED
confidence: rage.tools estimate low
---
## _SET_EFFECT_LEVEL_FOR_PED

```c
// 0x4BAA8037E4C3064B
void _SET_EFFECT_LEVEL_FOR_PED(Ped p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6920",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_EFFECT_LEVEL_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Effect component shared with _SET_PED_DRUNKNESS (slot 10 is drunkness); picks slot 12 or 13 from the bool and sets its level clamped 0..1 via vfunc +0x28; discoverables sets (player, 1.0, 0)."
}
```
