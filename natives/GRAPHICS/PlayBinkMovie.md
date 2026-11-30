---
ns: GRAPHICS
aliases: ["_PLAY_SCRIPTED_MAP_ANIMATION"]
confidence: rage.tools exe-ghidra-official
---
## PLAY_BINK_MOVIE

```c
// 0xA5016779EEC949E3
void PLAY_BINK_MOVIE(int binkMovie);
```

## Parameters
* **binkMovie**:

## Research
```json
{
 "rva": "0x03C0FCD0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "resolves the bink movie handle (shared with DRAW_BINK_MOVIE/_PAUSE_BINK_MOVIE) and sets its playing state bits +0x4f8; scripts call it right after SET_BINK_MOVIE_VOLUME/SET_BINK_MOVIE_AUDIO_FRONTEND on the same handle",
 "estimate": "OBJECT::_PLAY_SCRIPTED_MAP_ANIMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> 140dc57f0(&obj, id) then 141743c70(obj); the id comes from 0x41A3(content hash \"design_content_exclusive/csc_mlm_wrhs_bnk2_blcny\", ...), alternates with 0xC8E7 on the same ids, later released by 0x1F33; must sort between _PLAY_POSTFX and _PRELOAD_POSTFX"
}
```
