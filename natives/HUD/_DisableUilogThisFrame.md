---
ns: HUD
confidence: rage.tools estimate low
---
## _DISABLE_UILOG_THIS_FRAME

```c
// 0xAEB8E37D5C576D96
void _DISABLE_UILOG_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x03E83BE0",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_DISABLE_UILOG_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: OR [DAT_149dc5c30]+0xa0,1; 140c5dcf0 clears bit 0 each frame and bit 0 blocks 140c5dd80, which otherwise reports pending items in seven queues (+0xac..+0x11f0) and no conversation (DAT_14ab739c0); called every frame with an input-layer disable in cutscene-like stages, cw _UILOG_PRINT_CACHED_OBJECTIVE; manager identity unconfirmed"
}
```
