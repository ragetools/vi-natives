---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_ASSET_ITEM_TRIGGER_FROM_POSITION

```c
// 0x1D7161413525F8A0
void _AUDIO_ASSET_ITEM_TRIGGER_FROM_POSITION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1960",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item idx, vector): FUN_144c0f7f0 indexes asset-item pool D (DAT_14aa53888, 32x0x60) and FUN_144864d20 appends the 16-byte position to the item's list (+0x50 cap/+0x54 count/+0x58 array) and sets +0x34 (trigger) and +0x37 (positional) to 1; sits after 0x1D78 (1/0, likely TRIGGER_FROM_FRONTEND) which follows _AUDIO_ASSET_ITEM_TRIGGER_FROM_ENTITY, mirroring the ACTIVATE_/DEACTIVATE_ FROM_ENTITY<FRON"
}
```
