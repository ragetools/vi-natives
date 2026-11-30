---
ns: MISC
aliases: ["GET_FORMATION_ROTATION"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_ENTRY_VECTOR_ARRAY

```c
// 0xD708C40729D70744
Entity _GET_GLOBAL_SETTINGS_ENTRY_VECTOR_ARRAY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FF400",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_ENTRY_VECTOR_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of 0x2BFC on table +0x128 of the +0x180 store, element stride 0x10; script copies it into a Vector3 list"
}
```
