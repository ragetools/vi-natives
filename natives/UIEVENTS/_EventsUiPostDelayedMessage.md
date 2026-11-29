---
ns: UIEVENTS
confidence: rage.tools estimate low
---
## _EVENTS_UI_POST_DELAYED_MESSAGE

```c
// 0xE20766938C210BCF
void _EVENTS_UI_POST_DELAYED_MESSAGE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CCC50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "UIEVENTS::_EVENTS_UI_POST_DELAYED_MESSAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delayMs, hash, int) -> 1444d10d0 -> 1427f7ab0 on DAT_14ab83dc8: needs both non-zero, takes a sequence number (+0xb8) and queues (1427f6da0); scripts pass 2500 and a message hash; unordered region"
}
```
