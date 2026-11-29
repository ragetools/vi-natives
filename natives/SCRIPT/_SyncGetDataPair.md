---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_PAIR

```c
// 0xED88418E78E0E0C3
BOOL _SYNC_GET_DATA_PAIR(int p0, int p1, Any* p2, Any* p3);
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
 "estimate": "SCRIPT::_SYNC_GET_DATA_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, &i64, &16 bytes) -> bool; scripts zero both outputs first and return Task.FromResult on failure; placeholder"
}
```
