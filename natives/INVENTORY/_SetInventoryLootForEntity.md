---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _SET_INVENTORY_LOOT_FOR_ENTITY

```c
// 0x9B10D2F10DC7C11E
void _SET_INVENTORY_LOOT_FOR_ENTITY(int p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E90980",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "INVENTORY::_SET_INVENTORY_LOOT_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (flag, entity, item info i64): FUN_143e96110 resolves a dynamic entity (FUN_1407ba630), FUN_1450e1440(entity, 0), stores the item through FUN_1410ff7b0 when given, and resets component FUN_1450da490 +0x1030 = -1 / +0x1038 default when flag is 0; callers fill ITEMDATABASE_FILLOUT_ITEM_INFO first and test IS_ENTITY_A_PED / GET_IS_ANIMAL (loot); before _SET_ITEM_PROMPT_INFO_REQUEST"
}
```
