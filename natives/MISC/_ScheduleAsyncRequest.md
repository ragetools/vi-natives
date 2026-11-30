---
ns: MISC
confidence: rage.tools estimate low
---
## _SCHEDULE_ASYNC_REQUEST

```c
// 0xDA34BB10F77B476C
Any _SCHEDULE_ASYNC_REQUEST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A8DB90",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_SCHEDULE_ASYNC_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(byte kind, object, type handle) -> Task: fetches the thread's 0x9a9b4636 object and queues a 0x50-byte request in 14a922dc8 (async helpers shared with _PARSEDDATA_REQUEST_FILE_ASYNC); story000 awaits it with kind 6"
}
```
