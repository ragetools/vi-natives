---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_MISSION_DISPATCH_ENABLED

```c
// 0xD7E57470B7F6F964
void _SET_MISSION_DISPATCH_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90C70",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_MISSION_DISPATCH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): FUN_143e95ff0 resolves the incident and, if +0x2b58 == 1, sets bit 43 of the flags +0xb240; meaning unread; after 0x1DE2, before SET_MISSION_FLAG"
}
```
