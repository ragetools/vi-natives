---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_INT_PARAM

```c
// 0xBA6669384FF81113
void _SET_ANIMPOSTFX_INT_PARAM(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C124B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_INT_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (postfx hash, int, int) -> FUN_1429112a0 (checks FUN_1428dfcd0, takes the anim-postfx stack lock DAT_14ab76158 like E923/51E8/8D49); meditationminigame passes 0x0E9531A5 (just tested with _ANIMPOSTFX_IS_STACKHASH_PLAYING), 2, an int; GTA VI postfx natives are verb-first (_PLAY_POSTFX, _PRELOAD_POSTFX), so a setter must start SET_A.. to sort below SET_BINK_MOVIE_TIME; parameter mean"
}
```
