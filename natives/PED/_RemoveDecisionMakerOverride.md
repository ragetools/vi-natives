---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_DECISION_MAKER_OVERRIDE

```c
// 0xB5420FA979ACD641
void _REMOVE_DECISION_MAKER_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10D70",
 "calls": 425,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(Ped) -> void: ped decision-maker component (FUN_144fdf400, also used by SET_DECISION_MAKER) -> FUN_140dfce80(+0x6860, slot 1) zeroes slot 1 then re-evaluates; exact inverse of 0x7E61DEB7 which writes slot 1; sorts REMOVE_DECALS_IN_RANGE..REMOVE_ENTITY_FROM_ENTITY_MASK"
}
```
