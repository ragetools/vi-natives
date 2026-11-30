---
ns: MISC
aliases: ["GET_FORMATION_POSITION"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_ENTRY_INT_ARRAY

```c
// 0x2C9486A292777E21
Entity _GET_GLOBAL_SETTINGS_ENTRY_INT_ARRAY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FF390",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_ENTRY_INT_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of 0x2BFC on table +0xC8 of the +0x180 store, element stride 4; script copies it into an int list"
}
```
