---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_ASSIGN_REQUEST_CALLBACK

```c
// 0x272F4B91CAB1B055
void _TAG_ASSIGN_REQUEST_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465CD0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_ASSIGN_REQUEST_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate) -> 141b762b0 -> 141b76450: current script record (1417f8520) +0x20 released then reassigned; the script teardown 141bf4ff0 releases +0x20 and +0x2c; the callback func(p0, id) sets a done flag; verb and noun are guesses within ARE_SCOPE..CLEANUP_SCOPE"
}
```
