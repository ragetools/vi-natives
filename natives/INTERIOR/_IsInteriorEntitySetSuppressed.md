---
ns: INTERIOR
confidence: rage.tools estimate low
---
## _IS_INTERIOR_ENTITY_SET_SUPPRESSED

```c
// 0xAB6E5C88EE520CAC
BOOL _IS_INTERIOR_ENTITY_SET_SUPPRESSED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E93570",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INTERIOR::_IS_INTERIOR_ENTITY_SET_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interior, set hash) -> bool: interior pool DAT_149e576c8 record, hash set +0x128/+0x130 (neither the active list +0x100 nor the defined list +0xc8/+0x20/+0xe8); scripts: if true they call 0x7A3440DE, then ACTIVATE_INTERIOR_ENTITY_SET; after DEACTIVATE, if false they call 0x26FA619E; between IS_INTERIOR_ENTITY_SET_ACTIVE and _IS_INTERIOR_ENTITY_SET_VALID"
}
```
