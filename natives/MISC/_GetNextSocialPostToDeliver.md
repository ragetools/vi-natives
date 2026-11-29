---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NEXT_SOCIAL_POST_TO_DELIVER

```c
// 0xA536E843692D1ABF
int _GET_NEXT_SOCIAL_POST_TO_DELIVER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2730",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NEXT_SOCIAL_POST_TO_DELIVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (array 2 cells) -> hash: 142f74da0 resumes a global cursor (DAT_1492dfbe0/e4) over the groups at DAT_1492dfb90+0x80, returns the next member not in the given array; same 36..84 h timer pattern as 0xB4AE; noun SOCIAL guessed for the dfb90 store (S sorts it)"
}
```
