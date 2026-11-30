---
ns: PED
aliases: ["IS_PED_CARRYING_SOMETHING", "_IS_PED_CARRYING_ITEM"]
confidence: rage.tools estimate low
---
## _IS_PED_CHARACTERISTIC_SET_MATCHED

```c
// 0x77EB5C9408E69D2F
BOOL _IS_PED_CHARACTERISTIC_SET_MATCHED(Ped p0, Hash p1);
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
 "estimate": "PED::_IS_PED_CHARACTERISTIC_SET_MATCHED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, item hash) -> item record (+8 list, +0x10 count) of (slot, value) pairs, each compared with the ped component's slot byte table +0x661; true when all match; used before CAN_START_ITEM_INTERACTION; carrying vs wearing unclear",
 "scripthook_vi_guess": "IS_PED_CARRYING_SOMETHING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
