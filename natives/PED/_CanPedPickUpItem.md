---
ns: PED
confidence: rage.tools estimate low
---
## _CAN_PED_PICK_UP_ITEM

```c
// 0x886750AC410F0141
BOOL _CAN_PED_PICK_UP_ITEM(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7340",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CAN_PED_PICK_UP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, i64 item key) -> bool: 144beeef0: 140a35100(DAT_14ab7f988, key) then the same 144beef50 test; scripts pass inventory item keys such as 0xCC8B2EC5037E818D beside CREATE_ITEMSET and FIND_ALL_ATTACHED_CARRIABLE_ENTITIES"
}
```
