---
ns: STREAMING
aliases: ["HAS_ANIM_SET_LOADED", "_HAS_FACIAL_CLIP_SET_LOADED"]
confidence: rage.tools estimate low
---
## _HAS_CUT_FILE_LOADED

```c
// 0xAA54B6477A470FBA
BOOL _HAS_CUT_FILE_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04469520",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_HAS_CUT_FILE_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> bool: hash map DAT_14ab73ae8, resource lookup 14548f2d0(registry, 0x28, hash) and load state; same map as request 0x8C866061FC2240D2 and remove 0x8FBDCB9F60CB7219; script requests when false; asset noun kept from those siblings",
 "scripthook_vi_guess": "HAS_ANIM_SET_LOADED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
