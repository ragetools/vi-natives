---
ns: MISC
aliases: ["GET_GANG_TERRITORY_SIZE"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_RECORD_VECTOR_ARRAY

```c
// 0x094D350D658FC9FF
Entity _GET_GLOBAL_SETTINGS_RECORD_VECTOR_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF680",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_RECORD_VECTOR_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "int-keyed store +0x30, table +0x128, stride 0x10; script copies into a Vector3 list; twin of 0xD708"
}
```
