---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_EVENT_LISTENER

```c
// 0x972F65B47FA3C102
Any _ADD_EVENT_LISTENER(Any* p0, Any p1);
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
 "estimate_evidence": "confidence:low: (object, System.Delegate) -> handle: FUN_140976e30 -> FUN_140976e40(delegate, object); one program (0xED6778B1) stores the result after building a delegate on a class method; no bracket (handler 0x3ED6EC0 has no named neighbour); word from the model"
}
```
