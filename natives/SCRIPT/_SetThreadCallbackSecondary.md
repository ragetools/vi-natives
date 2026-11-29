---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_THREAD_CALLBACK_SECONDARY

```c
// 0x81C0D8996594720F
void _SET_THREAD_CALLBACK_SECONDARY(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CCFE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_THREAD_CALLBACK_SECONDARY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate) -> 141501680 -> 141867d60(1, delegate): per-thread table DAT_1474f92b0/b8 (0x150 groups), slot 1; registered together with 0xFC60 (slot 0) at script start, each delegate down-casts its object to one script type"
}
```
