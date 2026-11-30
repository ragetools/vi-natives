---
ns: PED
aliases: ["_SET_LAW_ACCURACY_MODIFIER"]
confidence: rage.tools estimate low
---
## _SET_INTENSITY_OF_PED_REACTION

```c
// 0x72E02A6409A77DFF
void _SET_INTENSITY_OF_PED_REACTION(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7310",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_INTENSITY_OF_PED_REACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub in this build: resolves the ped and does nothing. Scripts pass 0.25..1.0 beside SET_PED_ACCURACY, _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER and _SET_STAMINA_DEPLETION_MULTIPLIER; noun is a guess."
}
```
