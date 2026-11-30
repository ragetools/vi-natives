---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_EVENT_LISTENER

```c
// 0x972F65B47FA3C102
Any _ADD_EVENT_LISTENER(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03ED6EC0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_ADD_EVENT_LISTENER",
 "estimate_confidence": "low",
 "estimate_evidence": "140976E30 allocates a listener from pool 0x1498FA980 binding a script delegate to an object (same machinery as ANIMSCRIPT blackboard listeners) and returns it; scripts store the result after building a delegate on a class method."
}
```
