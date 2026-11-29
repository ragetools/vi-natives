---
ns: GRAPHICS
aliases: ["ENABLE_MOVIE_SUBTITLES"]
confidence: rage.tools estimate low
---
## _ENABLE_PLAYER_VIEW_EFFECT

```c
// 0xCBF612621AD6D7E4
void _ENABLE_PLAYER_VIEW_EFFECT(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07EF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ENABLE_PLAYER_VIEW_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (BOOL) -> 143c34540 stores the byte DAT_14ab43358, read by 14073cd40/1425f6a50/1425f6b60 (not decompiled); scripts turn it off when IS_FIRST_PERSON_CAMERA_ACTIVE and on in cleanup; the global sits in the 14ab42e..14ab43 block of the bink/script-texture code; placeholder that sorts before ENABLE_PROCOBJ_CREATION",
 "scripthook_vi_guess": "ENABLE_MOVIE_SUBTITLES",
 "scripthook_vi_confidence": "inferred-medium"
}
```
