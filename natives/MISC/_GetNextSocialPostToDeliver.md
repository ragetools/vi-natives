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
 "estimate_evidence": "Takes a 2-cell script array; resumes a global cursor over the groups at DAT_1492dfb90+0x80 and returns the next member (resolved via the 0x9407/0xCF39 tables) not in the array, else -1; called in a loop while a timer has passed."
}
```
