---
ns: VOLUME
confidence: rage.tools estimate low
---
## _TRY_ACQUIRE_VOLUME_LOCK

```c
// 0xCC7409CF0061A380
BOOL _TRY_ACQUIRE_VOLUME_LOCK(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96540",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VOLUME::_TRY_ACQUIRE_VOLUME_LOCK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&volume lock args) -> bool: 144a99470 parses the same 10-cell args struct REQUEST_VOLUME_LOCK_WITH_ARGS takes (141d5b2d0) and runs it synchronously on DAT_14a922f78 (142b30a80); callers retry with it after GET_VOLUME_LOCK_REQUEST_STATUS == 3 and pick a location when it is true; acquire vs test not settled"
}
```
