---
ns: AUDIO
confidence: rage.tools estimate medium
---
## _AUDIO_ASSET_ITEM_IS_ACTIVE

```c
// 0x454D276746C6CF29
BOOL _AUDIO_ASSET_ITEM_IS_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF15B0",
 "calls": 83,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_AUDIO_ASSET_ITEM_IS_ACTIVE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: before AUDIO_ASSET_ITEM_DEACTIVATE_FROM_ENTITY; (item) -> bool: D pool item vfunc +0x28; scripts deactivate an item when it returns true, and activate it when 0x18FA is true and this is false; NOTE the handler lies between _AUDIO_ASSET_ITEM_CREATE and _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_ENTITY, so IS_ breaks the first-pass ASSET_ITEM words (DEACTIVATE is likely not the engine's verb)"
}
```
