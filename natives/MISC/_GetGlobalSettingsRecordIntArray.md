---
ns: MISC
aliases: ["GET_GANG_TERRITORY_EXTENTS"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_RECORD_INT_ARRAY

```c
// 0x0CA73D1CBCB7EB67
Entity _GET_GLOBAL_SETTINGS_RECORD_INT_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF610",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_RECORD_INT_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "int-keyed store +0x30, table +0xC8, stride 4; script copies into an int list; twin of 0x2C94"
}
```
