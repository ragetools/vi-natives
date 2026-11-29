---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LINKED_ITEMS

```c
// 0x004F03956E95666E
Entity _GET_LINKED_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2360",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LINKED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> 2-cell span: FUN_142f74990 binary-searches table 0x1492dfb80 (+0xa8 list, 0x18-byte entries) and returns {data pointer, count, stride 0x10}; scripts read its length; 0x3B9F6C4A576A5640 is used beside it; noun a guess"
}
```
