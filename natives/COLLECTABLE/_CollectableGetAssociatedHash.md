---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_ASSOCIATED_HASH

```c
// 0x091F78A6E0F81670
int _COLLECTABLE_GET_ASSOCIATED_HASH(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCECE0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_ASSOCIATED_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item) -> hash: 14208dee0 resolves the item (14154f340) and returns definition +0x48 (140019da0 copy); scripts pass it to 0x4472 (_SET_INTERACTION_PROMPT_TYPE estimate) on the item entity; meaning of the field not traced; bracket CATEGORY_HAS_ITEM..0xF137"
}
```
