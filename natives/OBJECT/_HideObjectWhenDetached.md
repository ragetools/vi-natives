---
ns: OBJECT
aliases: ["_HIDE_OBJECT"]
confidence: rage.tools estimate low
---
## _HIDE_OBJECT_WHEN_DETACHED

```c
// 0x832176EF02C98921
void _HIDE_OBJECT_WHEN_DETACHED(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C14070",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_HIDE_OBJECT_WHEN_DETACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "(object, bool) -> object component 144dd11e0 +0x304 bit 29 = toggle; scripts set 1 during cleanup of carried objects; like HIDE_PORTABLE_PICKUP_WHEN_DETACHED (that name is taken).",
 "scripthook_vi_guess": "HIDE_PORTABLE_PICKUP_WHEN_DETACHED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
