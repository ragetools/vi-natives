---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_AMMO_BY_GUID

```c
// 0xD7510256C5C1AE15
int _REMOVE_INVENTORY_AMMO_BY_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8BF40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_REMOVE_INVENTORY_AMMO_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, &guid) -> int: 1457c19a0 (not decompilable); its only caller is the shared wrapper identical to 0x462A's (inventory id from Method_55, guid argument); REMOVE_ forced by REMOVE_ALL_PED_WEAPONS..REMOVE_PED_WEAPONS_OF_TYPE; what it removes is unknown"
}
```
