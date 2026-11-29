---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_RECORD

```c
// 0x6831EE4F62630BBA
BOOL _SYNC_GET_RECORD(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044657A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&a, &b) -> bool; one call site clears the output on failure; placeholder ordered between x12's 0x0BBF and 0x6E17"
}
```
