---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_CONFLICTING_OUTFIT_COLLECTION_ITEMS

```c
// 0x24B7F84B4D189D25
void _REMOVE_CONFLICTING_OUTFIT_COLLECTION_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8EF60",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_CONFLICTING_OUTFIT_COLLECTION_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (outfitCollection int16, hash array) -> void: rejects index -1 like the outfit-collection natives, 1427ca3e0 builds sorted lists from the array (and 0x1478aba74/78 via 1427c2fb0) then removes items through 142777040 (the core of 0x0154); which items conflict is a guess"
}
```
