---
ns: AUDIO
aliases: ["AUDIO_SET_SCRIPT_PRIORITY"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_ASSET_CLEANUP

```c
// 0x4FFB01E04EA762C6
void _AUDIO_ASSET_CLEANUP(int asset);
```

## Parameters
* **asset**:

## Research
```json
{
 "rva": "0x04BF12B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_1415183a0: index<16 into the asset pool (stride 0x80, the pool _AUDIO_ASSET_CREATE fills), decrements the slot's refcount and its parent chain; called from a script class's dispose Method_0 with its handle; twin of 0xEF18 for items; sorts before _AUDIO_ASSET_CREATE",
 "estimate": "AUDIO::AUDIO_SET_SCRIPT_PRIORITY",
 "estimate_confidence": "low"
}
```
