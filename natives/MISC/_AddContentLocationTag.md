---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ADD_CONTENT_LOCATION_TAG

```c
// 0x415DC3BF59158479
BOOL _ADD_CONTENT_LOCATION_TAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCD610",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142f69490(location, hash): content-location table DAT_149e25070 entry (141522d20) appends the hash to its list +0x28/+0x2c/+0x30 if absent, then refreshes the entry (140314900 on manager DAT_149e24fe0); 0x35AA1A4E49E43CEA (REMOVE_ range) is its inverse in state swaps 0x72A03928/0x9573EE81; bracket start of run..ADD_TO_CLOCK_TIME; TAG is a guess"
}
```
