---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_ITEM_ACTIVATE_FROM_ENTITY

```c
// 0x79D1FF578D38C62B
void _AUDIO_ASSET_ITEM_ACTIVATE_FROM_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF13C0",
 "calls": 913,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item, entity): 145830050 pushes the entity onto the item list +0x40 and sets flag +0x35; the update runs handler vt+0x60 per entity and sets the active byte +0x38=1; new: the item pool's creator 0x67CF is shipped as _AUDIO_ASSET_ITEM_CREATE and the handler order fixes the verbs: the active-setting trio (79D1 entity, D248 no location, EC81 position) lies between _AUDIO_ASSET_CREATE and _AUDIO_ASSE"
}
```
