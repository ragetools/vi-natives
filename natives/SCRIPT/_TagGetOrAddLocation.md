---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_GET_OR_ADD_LOCATION

```c
// 0xE0A3C79332FCC599
BOOL _TAG_GET_OR_ADD_LOCATION(Hash tag, int scope);
```

## Parameters
* **tag**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x04466E80",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag,scope): 1429f90f0 find-or-add on scope list +0x190 (stride 0x10, data via 1429f96f0 shared with _TAG_GET_TRANSFORM), state 2, job 2; type unidentified, noun a guess. | blind second reading: _TAG_GET_OR_ADD_OBJECT"
}
```
