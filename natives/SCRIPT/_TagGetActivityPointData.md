---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ACTIVITY_POINT_DATA

```c
// 0xEEDDBDF1A91D70A6
BOOL _TAG_GET_ACTIVITY_POINT_DATA(unsigned int p0, unsigned int p1, Any* p2);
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
 "estimate_evidence": "confidence:low: (tag, scope, &out) -> 142a042d0 copies a 48-byte record, returns found: the _DATA getter shape; its container is not one of the scope record type lists (reads [r9]+0xe8/+0xf0); scripts use the position and heading for _0x15BC (deferred coords and heading) of the player; type word is a guess"
}
```
