---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NEXT_NEWS_ITEM_TO_DELIVER

```c
// 0xB4AE3238384F9D22
int _GET_NEXT_NEWS_ITEM_TO_DELIVER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD26C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NEXT_NEWS_ITEM_TO_DELIVER",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a 2-cell script array; picks a random start in DAT_1492dfbe8's SwissTable and returns the first enabled entry (+0x38 == 1) not already in the array. shared.cs calls it on a timer and hands the hash on."
}
```
