---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_FISHING_LINE_DATA

```c
// 0xE0F77EF5F108143D
BOOL _GET_FISHING_LINE_DATA(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A830F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_FISHING_LINE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves an object or a ped's held weapon (rod resolver 144ab2530), component entry 0xF8C4FCF4, and 142553d20 fills a 3-float struct. The fishing story script compares f_0 with f_4 - 0.1."
}
```
