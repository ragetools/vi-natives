---
ns: STREAMING
aliases: ["REMOVE_ANIM_SET"]
confidence: rage.tools estimate low
---
## _REMOVE_FACIAL_CLIP_SET

```c
// 0x8FBDCB9F60CB7219
void _REMOVE_FACIAL_CLIP_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04469CF0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_REMOVE_FACIAL_CLIP_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash); same DAT_14ab73ae8 map and 14548f2d0(registry, 0x28, hash) as 0xAA54B6477A470FBA, then registry vfA8(0x28, hash, 0, 1) releases it; sorts REMOVE_CLIP_SET < x < REMOVE_IPL_HASH; noun is a guess",
 "scripthook_vi_guess": "REMOVE_ANIM_SET",
 "scripthook_vi_confidence": "inferred-medium"
}
```
