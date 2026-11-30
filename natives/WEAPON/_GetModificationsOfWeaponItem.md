---
ns: WEAPON
aliases: ["_GET_MODEL_WEAPON_COMPONENTS"]
confidence: rage.tools estimate low
---
## _GET_MODIFICATIONS_OF_WEAPON_ITEM

```c
// 0xEA6BBD45D8A1E164
BOOL _GET_MODIFICATIONS_OF_WEAPON_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A847F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_MODIFICATIONS_OF_WEAPON_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "item key -> table DAT_14a922f88, 145220bc0 builds the item's component list and copies its hashes into the script array, true on success; scripts check _ITEMDATABASE_DOES_ITEM_HAVE_TAG then foreach the list; noun guessed"
}
```
