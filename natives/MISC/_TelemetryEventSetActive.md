---
ns: MISC
aliases: ["_TELEMETRY_ACTIVITY_END"]
confidence: rage.tools estimate low
---
## _TELEMETRY_EVENT_SET_ACTIVE

```c
// 0x629D2BBBEED19861
void _TELEMETRY_EVENT_SET_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CABF0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_EVENT_SET_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145b83cc0: looks the handle up in the record store of 0x4B19/0x92F2 (lock DAT_1498c0e70) and, when found and the bool is false, finishes it; scripts call it on a stored record before setting fields"
}
```
