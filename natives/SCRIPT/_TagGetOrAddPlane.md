---
ns: SCRIPT
aliases: ["_0x5716968D2FBDBE38"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_OR_ADD_PLANE

```c
// 0x5716968D2FBDBE38
BOOL _TAG_GET_OR_ADD_PLANE(Hash tag, Hash scope);
```

## Parameters
* **tag**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x04467030",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag, scope) bool guarding a following entity getter (0x3E87) with the same tag; shares the get-or-add helpers. Sorts between GET_OR_ADD_PICKUP and PROP; noun guessed. | third blind reading agrees: _TAG_GET_OR_ADD_POINT"
}
```
