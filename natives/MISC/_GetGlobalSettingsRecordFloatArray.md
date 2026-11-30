---
ns: MISC
aliases: ["GET_GANG_HIDEOUT_COORDS"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_RECORD_FLOAT_ARRAY

```c
// 0x924D50736A78FDA3
Entity _GET_GLOBAL_SETTINGS_RECORD_FLOAT_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF4C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_RECORD_FLOAT_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144518250: store at settings global +0x30, table +0xF8 searched by field hash then int id, returns {ptr,count,stride 4}; script copies into a float list; int-keyed twin of 0x2BFC"
}
```
