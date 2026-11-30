---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WEAPON_CATEGORY_FROM_GUID

```c
// 0x9A7476CB0B95515E
Hash _GET_WEAPON_CATEGORY_FROM_GUID(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A87A70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_WEAPON_CATEGORY_FROM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Inventory map DAT_14a922bd8 by id (from _INVENTORY_GET_INVENTORY_ID_FROM_PED), weapon item by GUID, returns 1/2/4 by which weapon tag bit 144aa9d50 finds, else 0; script compares with 4."
}
```
