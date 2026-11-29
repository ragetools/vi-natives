---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_ITEM_BY_GUID

```c
// 0x3785B81DE362C478
int _REMOVE_INVENTORY_ITEM_BY_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8BFA0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_REMOVE_INVENTORY_ITEM_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, &guid) -> int: inventory DAT_14a922bd8 (140b44d50), guid key (1410ff7b0) resolved by 140c59a70, then 142ec0d10(inventory+400, &result, item, 0x8F86DE4F); 0x8F86DE4F is the reason REMOVE_ALL_PED_WEAPONS (0xB6BD) passes; scripts call it on the player's weapon guids before SET_CURRENT_PED_WEAPON"
}
```
