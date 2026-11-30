---
ns: MISC
aliases: ["GET_GANG_SPAWN_COORDS"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_RECORD_GUID_ARRAY

```c
// 0x7EE9354ECFC00A3E
Entity _GET_GLOBAL_SETTINGS_RECORD_GUID_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF530",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_RECORD_GUID_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "int-keyed store +0x30, table +0x140, stride 0x10; script copies into a System.Guid list; twin of 0x2785"
}
```
