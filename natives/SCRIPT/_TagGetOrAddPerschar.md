---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_OR_ADD_PERSCHAR

```c
// 0xC7A809F88942CC76
BOOL _TAG_GET_OR_ADD_PERSCHAR(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466F50",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope) -> bool: 144474b20 -> 142a093d0, a find-or-add that works on the PERSCHAR slot table +0x13090/+0x13098 (145ebf620) with data reader 142a042d0; get-or-add order ped(0x71F7) < PERSCHAR < PICKUP(0x10EB) < PROP; conflicts with x12's low name for 0x5716, which sorts after PICKUP and so cannot be PERSCHAR"
}
```
