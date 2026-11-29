---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_LOCATION_RESTRICTED_UNTIL

```c
// 0x664FF060F67AC7ED
void _SET_LOCATION_RESTRICTED_UNTIL(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A90440",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_LOCATION_RESTRICTED_UNTIL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool, time) -> 141224220(id, 1, bool, time, 1, 1): twin of 0x2FD5 with kind 1, always called right after it with flag +0x68; words guessed"
}
```
