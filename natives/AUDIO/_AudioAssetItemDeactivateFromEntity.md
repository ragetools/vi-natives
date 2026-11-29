---
ns: AUDIO
confidence: rage.tools estimate medium
---
## _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_ENTITY

```c
// 0xCF10B9349B27F688
void _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF16C0",
 "calls": 677,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_ASSET_ITEM_DEACTIVATE_FROM_ENTITY",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: after AUDIO_ASSET_ITEM_IS_ACTIVE; (item, entity): 145866580 pushes the entity and sets flag +0x36; the update runs vt+0x78 per entity and clears active +0x38=0; first of the clearing trio CF10/F312/5BCD, which sits after shipped _AUDIO_ASSET_ITEM_CREATE as DEACTIVATE sorts; inverse of 79D1"
}
```
