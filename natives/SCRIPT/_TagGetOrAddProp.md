---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_OR_ADD_PROP

```c
// 0x9ED008F5E359FFF8
BOOL _TAG_GET_OR_ADD_PROP(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467090",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, flags) -> 144474500 -> 142a064f0: MOV [rsp+0x20],0x8DA61C38 = joaat(prop); CALL 1429fa0f0 (generic find-or-add, state 2, load job); returns index != -1; scripts pass (tag, Intro, 0)"
}
```
