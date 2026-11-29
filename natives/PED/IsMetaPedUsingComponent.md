---
ns: PED
confidence: rage.tools exe-behaviour+list
---
## IS_META_PED_USING_COMPONENT

```c
// 0xB9548C32BD16DC09
BOOL IS_META_PED_USING_COMPONENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8BF70",
 "calls": 212,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, item hash) -> bool: CPed -> item database lookups (thunk_FUN_143e22fc0 / FUN_143e24460), then the appearance component (FUN_1450a16e0) list +0x2c4 / +0x2c8 (FUN_143997fc0) or FUN_1408746b0 finds the item: true when the ped's look uses it; RDR2 name of the same (Ped, Hash) shape, not taken, between IS_ITEMSET_VALID and IS_POSITION_OCCUPIED; IS_META_PED_OUTFIT_EQUIPPED takes an outfit, not an "
}
```
