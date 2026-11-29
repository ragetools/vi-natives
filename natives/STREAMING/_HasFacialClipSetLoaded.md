---
ns: STREAMING
aliases: ["HAS_ANIM_SET_LOADED"]
confidence: rage.tools estimate low
---
## _HAS_FACIAL_CLIP_SET_LOADED

```c
// 0xAA54B6477A470FBA
BOOL _HAS_FACIAL_CLIP_SET_LOADED(int p0);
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
 "estimate": "STREAMING::_HAS_FACIAL_CLIP_SET_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool; hash map DAT_14ab73ae8 (+0x20 size, +0x28 groups of 16, stride 0x110), resource lookup 14548f2d0(registry, 0x28, hash), state 142277690; same map as REQUEST 0x8C866061FC2240D2 and REMOVE 0x8FBDCB9F60CB7219 (coastguardstealhelis: request 0xE21B9083, poll, remove); the asset noun is not shown by the code (model word kept; sorts CLIP_SET < x < COLLISION..IPL_HASH)",
 "scripthook_vi_guess": "HAS_ANIM_SET_LOADED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
