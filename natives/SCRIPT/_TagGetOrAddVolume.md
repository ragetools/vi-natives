---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_OR_ADD_VOLUME

```c
// 0x75E00FA63758A428
BOOL _TAG_GET_OR_ADD_VOLUME(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467240",
 "calls": 72,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag, scope) -> 144473ce0 -> 142a0bd40: find-or-add on scope list +0x160 whose data getter 142a04540 is the core of shipped _TAG_GET_VOLUME_DATA, state 2, job 1; scripts call (tag, scope) then test DOES_VOLUME_EXIST(_TAG_GET_VOLUME(tag))"
}
```
