---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_APPEARANCE_OF_OUTFIT_COLLECTION

```c
// 0xAFA09F8BEEEE7FB7
Entity _GET_APPEARANCE_OF_OUTFIT_COLLECTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E84BB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_APPEARANCE_OF_OUTFIT_COLLECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int16 collection handle -> 12-byte value copied from the record by 142778aa0 (needs loaded flags +0x7c/+0x7d, default 14aaeb6ec); script stores it into ped-creation params with _GET_PERSCHAR_MODEL_NAME and releases with _RELEASE_OUTFIT_COLLECTION"
}
```
