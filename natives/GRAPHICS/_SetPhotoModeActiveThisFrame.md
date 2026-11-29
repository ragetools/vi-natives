---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_PHOTO_MODE_ACTIVE_THIS_FRAME

```c
// 0x21A3A4042A77F3DC
void _SET_PHOTO_MODE_ACTIVE_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x03C15AD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_PHOTO_MODE_ACTIVE_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk_FUN_1428c0430 copies frame counter DAT_14abbef40 into DAT_14692cf48, the THIS_FRAME pattern; visitcow and gamemodes call it with QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS and BEGIN_TAKE_HIGH_QUALITY_PHOTO; which system reads the flag is not checked"
}
```
