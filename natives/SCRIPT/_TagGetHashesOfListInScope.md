---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_HASHES_OF_LIST_IN_SCOPE

```c
// 0xE9E2F6F6EAE70607
Any _TAG_GET_HASHES_OF_LIST_IN_SCOPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466820",
 "calls": 427,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144476300 -> 142a1cc10(mgr, listHash, scopeHash) list record -> 1417b90d0 copies its u32 tags into a new managed array (140aeb590) and add-refs it; scripts read .Length and loop it, e.g. X(0xDFBC3835, 0x3832D576); scoped twin of 0x131BB29DFA1DB33C"
}
```
