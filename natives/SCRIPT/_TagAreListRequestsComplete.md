---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_ARE_LIST_REQUESTS_COMPLETE

```c
// 0x7C576EEA9CAD3220
BOOL _TAG_ARE_LIST_REQUESTS_COMPLETE(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04465C10",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "144479420 -> 142a1d220(mgr, list, scope, bool): 142a1cc10 list record in the scope, for each member 142a1cb20 checks record +0x44 request state (3 ready, 1/5 pass), false on the first not ready; scripts poll it after 0xB8EC on the same lists (0x59AF637F..0x3CF121C1); list twin of 0xCF9E ARE_SCOPE_REQUESTS_COMPLETE, sorts after _TAG_ACTIVATE_SCOPE"
}
```
