---
ns: SCRIPT
aliases: ["_AMBIENT_FEATURE_DISABLE"]
confidence: rage.tools estimate low
---
## _ANNOUNCE_ACTIVITY_END

```c
// 0xA87140F904F2F433
void _ANNOUNCE_ACTIVITY_END(BOOL p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BCB30",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_ANNOUNCE_ACTIVITY_END",
 "estimate_confidence": "low",
 "estimate_evidence": "posts message 0xBFA75777 or 0xE96B33EB (by the bool) through 141c9ca20; shared script clears f_14 right after; disable twin of 0x652B which also sets state; subsystem unknown"
}
```
