---
ns: MISC
aliases: ["GET_FORMATION_OFFSET"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_ENTRY_FLOAT_ARRAY

```c
// 0x2BFC148BF0492F25
Entity _GET_GLOBAL_SETTINGS_ENTRY_FLOAT_ARRAY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FF240",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_ENTRY_FLOAT_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445187b0: store at settings global DAT_149e25720 +0x180, table +0xF8 binary-searched by field hash then by 64-bit key (idHigh<<32|idLow), returns {ptr,count,stride 4}; script copies it into a float list; first of a float/guid/hash/int/vector set"
}
```
