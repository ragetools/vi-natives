---
ns: STREAMING
aliases: ["REMOVE_ANIM_SET", "_REMOVE_FACIAL_CLIP_SET"]
confidence: rage.tools estimate low
---
## _REMOVE_CUT_FILE

```c
// 0x8FBDCB9F60CB7219
void _REMOVE_CUT_FILE(int p0);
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
 "estimate": "STREAMING::_REMOVE_CUT_FILE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) looked up in map DAT_14ab73ae8, then streaming registry resource type 0x28 vfA8 release; twin of request 0x8C86 and has-loaded 0xAA54; script removes 0xE21B9083 in a rappel cleanup case; sorts REMOVE_CLIP_SET < x < REMOVE_IPL_HASH; noun guessed",
 "scripthook_vi_guess": "REMOVE_ANIM_SET",
 "scripthook_vi_confidence": "inferred-medium"
}
```
