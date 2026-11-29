---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_ALLOWS_ITEM

```c
// 0x97EF00AE2929FDB1
BOOL _INVENTORY_ALLOWS_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89700",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_ALLOWS_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, hash) -> bool: 143eae0b0 inventory record, 1400fd5a0(count +0x4f4, list +0x4f8, hash) membership test; scripts pass 0x3839ADD8, 0x8744F143, 0xB61CA7EC with jason's inventory; what the list holds is unknown"
}
```
