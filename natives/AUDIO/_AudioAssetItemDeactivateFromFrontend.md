---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_FRONTEND

```c
// 0xF3129B08E12A6992
void _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_FRONTEND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF1740",
 "calls": 183,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(item): 145870f70 sets flag +0x33; the update runs vt+0x80 and clears active +0x38=0; no-location member between CF10 (entity) and 5BCD (position) as FROM_FRONTEND sorts; noun from shipped _AUDIO_ASSET_ITEM_CREATE"
}
```
