---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_THREAD_CALLBACK_PRIMARY

```c
// 0xFC60D4FAC8B8742B
void _SET_THREAD_CALLBACK_PRIMARY(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD030",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_THREAD_CALLBACK_PRIMARY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate) -> 141867cd0 -> 141867d60(0, delegate): same per-thread table as 0x81C0, slot 0; called just before it"
}
```
