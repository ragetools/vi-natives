---
ns: MISC
aliases: ["_SET_EVENT_GROUP_TIME"]
confidence: rage.tools estimate low
---
## _SET_EVENT_FACTION_TIME

```c
// 0x4390F967CB756C77
void _SET_EVENT_FACTION_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15080",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_FACTION_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "Same group record, int +4; the caller passes CLOCK::_GET_SECONDS_SINCE_BASE_YEAR(); C393 resets the same field to -1."
}
```
