---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_CHARACTER_ROOT_GUID

```c
// 0x3A4F8A203A40DC55
void _INVENTORY_GET_CHARACTER_ROOT_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8A080",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "INVENTORY::_INVENTORY_GET_CHARACTER_ROOT_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, &guid) void: 143ea84a0 inventory record, entry [+0x70 + 8*byte 0x1498f78b4] and copies its Guid +0x20/+0x28; shared wrappers return it (null Global_98 if none) as a parent Guid; that the byte is a character index is a guess"
}
```
