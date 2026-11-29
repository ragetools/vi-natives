---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_RGB_FROM_PAINT_ITEM

```c
// 0xCC9674C536710C5C
BOOL _GET_RGB_FROM_PAINT_ITEM(int p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A858D0",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_RGB_FROM_PAINT_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mod item, &r, &g, &b) -> bool: 144aada80 finds the item in mod table DAT_14ab83eb8, its paint in DAT_14a922f70, 140019da0 resolves a packed colour, bytes 0/8/16 into the three ints; shared compares two slot items (0x5F92584040AFFA8B 0xFDB508CB / 0x96853611) channel by channel"
}
```
