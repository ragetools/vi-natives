---
ns: MISC
aliases: ["GET_GANG_TERRITORY_CENTRE"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_RECORD_HASH_ARRAY

```c
// 0x81117D3AD6C08F2B
Entity _GET_GLOBAL_SETTINGS_RECORD_HASH_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF5A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_RECORD_HASH_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "int-keyed store +0x30, table +0xE0, stride 4; script copies into a HashString list; twin of 0x85AE"
}
```
