---
ns: PED
confidence: rage.tools estimate low
---
## _CAN_PED_PICK_UP_ITEM_BY_HASH

```c
// 0x249E9AA3C3874C8E
BOOL _CAN_PED_PICK_UP_ITEM_BY_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC72E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CAN_PED_PICK_UP_ITEM_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> bool: 144bef020: 143048370(DAT_14ab7f988, hash) gives a definition index, 144beef50 runs 141b472d0(ped, 0, def) and the flag 0x18 test; sorts between 0xFA97 and 0x8867"
}
```
