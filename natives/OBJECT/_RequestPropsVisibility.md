---
ns: OBJECT
aliases: ["REQUEST_STREAMED_TEXTURE_DICT", "_REQUEST_PROPS_DETACH"]
confidence: rage.tools estimate low
---
## _REQUEST_PROPS_VISIBILITY

```c
// 0x7564A64B94C1FF5E
void _REQUEST_PROPS_VISIBILITY(const char* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11A90",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REQUEST_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Array of objects: for each, through its attach parent (144de6230), the same task flag +0x53 bit 0x40 or 141bd34a0(comp, BOOL); scripts pass a one-entity array with 0 after _SET_ENTITY_CARRYING_FLAG(e,8,1); undone by 0x7B82.",
 "scripthook_vi_guess": "REQUEST_STREAMED_TEXTURE_DICT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
