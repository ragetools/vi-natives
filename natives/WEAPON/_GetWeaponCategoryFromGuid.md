---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WEAPON_CATEGORY_FROM_GUID

```c
// 0x9A7476CB0B95515E
unsigned int _GET_WEAPON_CATEGORY_FROM_GUID(int p0, Any* p1);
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
 "estimate_evidence": "confidence:low: (inventory id, &guid) -> 0/1/2/4: map DAT_14a922bd8 by inventory id (from _INVENTORY_GET_INVENTORY_ID_FROM_PED), weapon item by GUID (1410ff7b0, 140c59a70), 144aa9d50 tests weapon tag 1 (1450e1330), a group check (+0x40), tag 0x22; the script acts when it is 4 and the ped is not shooting"
}
```
