---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_EXTENSION_FROM_SCRIPT_AREA

```c
// 0x5620AB87BC663474
void _REMOVE_EXTENSION_FROM_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A340",
 "calls": 318,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_EXTENSION_FROM_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order: must sort after the 0x9347/0x73AF names and before 0xE52E; code unchanged: finds extension type 0xd (144f93d60), deletes it, refreshes the area; mirror of 0x4C47CBFF01301B5A"
}
```
