---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_USE_ITEM

```c
// 0x57630A15EAAA0AC4
int _INVENTORY_USE_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B8B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_USE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Request type 0x5C1D1191FBC36CF7 (item hash +0x14, guid +0x18, quantity +0x28 clamped to the stack, reason +8); script refuses intrinsic items and equipped weapons first: consumes a quantity of a stack; sorts after the listing-guess _INVENTORY_USE_MISSION_INVENTORY only if that name is wrong"
}
```
