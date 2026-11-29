---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CAN_PED_EQUIP_ITEM

```c
// 0xC19A80D20BE2AE9D
BOOL _CAN_PED_EQUIP_ITEM(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7F600",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_CAN_PED_EQUIP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, item object) -> bool: ped weapon inventory 1450ab0d0, item key from the script object (1410ff7b0), item lookup 140c59a70, then tag/hash-set checks (+0x1454 bit 5, +0x1458 buckets) and 140577710/140577830 equip tests; just before _CAN_PED_EQUIP_WEAPON_GUID (X_SUFFIX sorts before X)"
}
```
