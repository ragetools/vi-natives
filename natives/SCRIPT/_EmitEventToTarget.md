---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _EMIT_EVENT_TO_TARGET

```c
// 0x926CFE74D7BCB3C4
void _EMIT_EVENT_TO_TARGET(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BDEE0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_EMIT_EVENT_TO_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, int, int, int, 2-cell thread id); 1444f6e70 = 1444f6d10(callback 142632150, ...), -1 means unset for the two ints; same family as 0xE16D7CEF323886E4 (event 0xA97DFEEA with the thread id from 0x6FBAC3921B05138F)"
}
```
