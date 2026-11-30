---
ns: SCRIPT
aliases: ["_SYNC_GET_DATA_PAIR"]
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_LIST

```c
// 0xED88418E78E0E0C3
BOOL _SYNC_GET_DATA_LIST(int p0, int p1, Any* p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044656E0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "14447aff0 -> 142b247a0: hash-map lookup then binary search by key; writes an 8-byte value and a {ptr, count, stride 8} array view to the outs; returns found. Scripts zero both outs first. Placeholder family for order."
}
```
