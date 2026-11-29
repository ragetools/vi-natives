---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_LOOKUP_BUNDLE_ITEM_COUNT

```c
// 0xE041D5177BD5F2F5
int _INVENTORY_LOOKUP_BUNDLE_ITEM_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8A9F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_LOOKUP_BUNDLE_ITEM_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, key) -> int: 143ea7360 item 14544f0a0, definition vfunc +0x90, returns +0x16c count; scripts loop 0..count with 0x2234 when 0xBEE0 reports tag 0xA9CC1A47 (bundle reading is a guess)"
}
```
