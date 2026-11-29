---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LOCATION_DATA

```c
// 0x83680C18D6BD6BBF
Any _GET_LOCATION_DATA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2490",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_LOCATION_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> struct reference: FUN_14127a480 returns a 4-cell record or default DAT_1492dfe48 and sets the found flag; script reads it as var[4]; follows 0x3B9F in the same bracket; owner table unresolved"
}
```
