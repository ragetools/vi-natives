---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_DECISION_MAKER_OVERRIDE

```c
// 0x7E61DEB7D20A1709
void _SET_DECISION_MAKER_OVERRIDE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12CC0",
 "calls": 741,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(Ped, hash) -> void: same component as SET_DECISION_MAKER, FUN_1404ae870 -> FUN_142d74db0(+0x6860, hash, slot 1) then re-evaluate; SET_DECISION_MAKER writes the base slot via FUN_140dfcf70; 98% hash literals; sorts before SET_DECISION_MAKER_TO_DEFAULT"
}
```
