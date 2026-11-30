---
ns: AUDIO
aliases: ["AUDIO_TRACK_PLAY_FROM_FRONTEND"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_ASSET_ITEM_TRIGGER_FROM_FRONTEND

```c
// 0x1D7887320A03644B
void _AUDIO_ASSET_ITEM_TRIGGER_FROM_FRONTEND(int assetItem);
```

## Parameters
* **assetItem**:

## Research
```json
{
 "rva": "0x04BF1910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Sets the trigger byte +0x31 of an asset-item slot (pool of 32 x 0x60); sits between _AUDIO_ASSET_ITEM_TRIGGER_FROM_ENTITY and _FROM_POSITION; script passes the id from _AUDIO_ASSET_ITEM_CREATE with no entity or coords.",
 "estimate": "AUDIO::AUDIO_TRACK_PLAY_FROM_FRONTEND",
 "estimate_confidence": "low"
}
```
