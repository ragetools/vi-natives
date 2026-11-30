---
ns: AUDIO
aliases: ["AUDIO_SOUND_STOP"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_ASSET_ITEM_CLEANUP

```c
// 0xEF18DF7F60B7E66F
void _AUDIO_ASSET_ITEM_CLEANUP(int item);
```

## Parameters
* **item**:

## Research
```json
{
 "rva": "0x04BF14F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_1421468b0: index<32 into the item pool (stride 0x60, used by the _AUDIO_ASSET_ITEM_ natives), decrements its refcount chain; called from a dispose Method_0 that then sets the handle to -1; sorts between ITEM_ACTIVATE_FROM_POSITION and ITEM_CREATE",
 "estimate": "AUDIO::AUDIO_SOUND_STOP",
 "estimate_confidence": "low"
}
```
