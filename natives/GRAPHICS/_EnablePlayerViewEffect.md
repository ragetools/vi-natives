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
 "estimate_evidence": "stores the bool in global byte DAT_14ab43358 (read by render code); scripts turn it off when IS_FIRST_PERSON_CAMERA_ACTIVE and on again in cleanup; modpapi's ENABLE_MOVIE_SUBTITLES does not fit the use",
 "scripthook_vi_guess": "ENABLE_MOVIE_SUBTITLES",
 "scripthook_vi_confidence": "inferred-medium"
}
```
