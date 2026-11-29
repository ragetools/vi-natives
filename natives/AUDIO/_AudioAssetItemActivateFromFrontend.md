---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_ASSET_ITEM_ACTIVATE_FROM_FRONTEND

```c
// 0xD248BA70D9C37382
void _AUDIO_ASSET_ITEM_ACTIVATE_FROM_FRONTEND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF1440",
 "calls": 78,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(item): FUN_1458c4430 indexes the D pool (32 x 0x60 at 0x14aa53888) and writes +0x32 = 1, the frontend activate flag of the subsystem map; one cell like _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_FRONTEND; lies between _AUDIO_ASSET_ITEM_ACTIVATE_FROM_ENTITY and _AUDIO_ASSET_ITEM_ACTIVATE_FROM_POSITION"
}
```
