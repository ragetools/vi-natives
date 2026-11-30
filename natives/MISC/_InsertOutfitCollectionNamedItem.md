---
ns: MISC
aliases: ["_IS_PERSCHAR_WEARING_OUTFIT"]
confidence: rage.tools estimate low
---
## _INSERT_OUTFIT_COLLECTION_NAMED_ITEM

```c
// 0x3E3C457F9E0D201B
BOOL _INSERT_OUTFIT_COLLECTION_NAMED_ITEM(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E82870",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_INSERT_OUTFIT_COLLECTION_NAMED_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "(collection, hash, model) -> bool: resolves the hash through the model's kit table (0x140dddf80) or the global one, builds the item key and calls 0x141d8e120 like 0x7022; scripts pass _GET_PERSCHAR_MODEL_NAME and test the result"
}
```
