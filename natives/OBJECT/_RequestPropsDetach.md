---
ns: OBJECT
aliases: ["REQUEST_STREAMED_TEXTURE_DICT"]
confidence: rage.tools estimate low
---
## _REQUEST_PROPS_DETACH

```c
// 0x7564A64B94C1FF5E
void _REQUEST_PROPS_DETACH(Any* p0, BOOL p1);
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
 "estimate": "OBJECT::_REQUEST_PROPS_DETACH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity array, bool): same request on each listed object through its holder (144de6230), 141bd34a0 or the +0x53 bit 0x40; after D3DC",
 "scripthook_vi_guess": "REQUEST_STREAMED_TEXTURE_DICT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
