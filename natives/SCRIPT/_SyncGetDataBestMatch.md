---
ns: SCRIPT
aliases: ["_SYNC_GET_DATA_BATCH"]
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_BEST_MATCH

```c
// 0xAC4B7EBCA298778F
BOOL _SYNC_GET_DATA_BEST_MATCH(Any p0, Any p1, Any p2, Any p3);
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
 "rva": "0x04465500",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_BEST_MATCH",
 "estimate_confidence": "low",
 "estimate_evidence": "(&a, &b, &c, hash array) -> bool: 14447b220 -> 142b23fc0: finds the local player's record (142b22440), zeroes *b, searches nearest entry (best distance starts FLT_MAX) through 1415b2b10; true when one was found; placeholder"
}
```
