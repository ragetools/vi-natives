---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ACTIVITY_POINT_DATA

```c
// 0xEEDDBDF1A91D70A6
BOOL _TAG_GET_ACTIVITY_POINT_DATA(Hash p0, Hash p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044663D0",
 "calls": 66,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_ACTIVITY_POINT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "144477a50: calls the _TAG_GET_TRANSFORM helper 142a042d0(mgr, tag, scope, 0) and copies the 48-byte record found to out; returns found. Scripts read two tags of a scope into coords; the record kind is a guess."
}
```
