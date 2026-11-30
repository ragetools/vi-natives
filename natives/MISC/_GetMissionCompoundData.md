---
ns: MISC
aliases: ["_GET_MISSION_AREA_INFO"]
confidence: rage.tools estimate low
---
## _GET_MISSION_COMPOUND_DATA

```c
// 0x05F23D92E3E4FE8D
BOOL _GET_MISSION_COMPOUND_DATA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0BA30",
 "calls": 285,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_MISSION_COMPOUND_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in the compound/area record table (142afa5a0, shared with _GET_COMPOUND_NUM_COMPLETED_TASKS) and memcpy's 0xA0 bytes of it to the out struct, returning whether found. 285 calls; callers read fields such as f_4C before clearing defensive areas."
}
```
