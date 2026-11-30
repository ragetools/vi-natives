---
ns: AUDIO
aliases: ["AUDIO_SOUND_IS_PLAYING"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_ASSET_IS_LOADED

```c
// 0xDD2C81B69A33AB27
BOOL _AUDIO_ASSET_IS_LOADED(int asset);
```

## Parameters
* **asset**:

## Return value

## Research
```json
{
 "rva": "0x04BF1360",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_144c0faa0: asset pool slot (index<16, stride 0x80) vfunc +0x20 -> bool, the same slot item pool 0x18FA reads (loaded/ready); a native.cs wrapper returns it for an asset handle; sorts between _AUDIO_ASSET_CREATE and _AUDIO_ASSET_ITEM_ACTIVATE_FROM_ENTITY",
 "estimate": "AUDIO::AUDIO_SOUND_IS_PLAYING",
 "estimate_confidence": "low"
}
```
