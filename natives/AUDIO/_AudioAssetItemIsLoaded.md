---
ns: AUDIO
confidence: rage.tools estimate medium
---
## _AUDIO_ASSET_ITEM_IS_LOADED

```c
// 0x18FA57490F9BD54C
BOOL _AUDIO_ASSET_ITEM_IS_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF1610",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_AUDIO_ASSET_ITEM_IS_LOADED",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: (item) -> bool: D pool item vfunc +0x20, the slot 0x89AA reads for a sound bank; scripts require it before _AUDIO_ASSET_ITEM_ACTIVATE_FROM_ENTITY/_FROM_POSITION; same order caveat as 0x454D (after it, before 0xAC83 and DEACTIVATE_FROM_ENTITY)"
}
```
