---
ns: PED
aliases: ["IS_PED_CARRYING_SOMETHING"]
confidence: rage.tools estimate low
---
## _IS_PED_CARRYING_ITEM

```c
// 0x77EB5C9408E69D2F
BOOL _IS_PED_CARRYING_ITEM(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCFE40",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_CARRYING_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, item hash) -> component FUN_144f12500, hash resolved by FUN_1403004d0, test FUN_140f3fe80(comp, +8, +0x10, 1); called with CAN_START_ITEM_INTERACTION; earlier estimate",
 "scripthook_vi_guess": "IS_PED_CARRYING_SOMETHING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
