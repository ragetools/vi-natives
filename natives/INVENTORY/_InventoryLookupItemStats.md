---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_LOOKUP_ITEM_STATS

```c
// 0x0B88DA9E042A8057
BOOL _INVENTORY_LOOKUP_ITEM_STATS(int p0, int p1, int p2, Any* p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E8AAB0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_LOOKUP_ITEM_STATS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, key, index, &a, &b, &c) -> bool: 143ea7230 140c38260(items, key) definition with type +0xec 5 or 6, 14001cef0 record (count +0x2c, 12-byte entries +0x30) writes the three dwords of entry index; noun guessed"
}
```
