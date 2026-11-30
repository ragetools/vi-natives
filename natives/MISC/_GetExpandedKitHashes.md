---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_EXPANDED_KIT_HASHES

```c
// 0x8A7A172421D89484
Any _GET_EXPANDED_KIT_HASHES(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E856A0",
 "calls": 60,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_EXPANDED_KIT_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "(db, kit hash) -> HashString[] (class 0xFB9ED3D410EDB0D9): kit lookup 140065fb0, gathers up to 0x28 hashes with attribute expansion; scripts call with (0, kit) and loop the array."
}
```
