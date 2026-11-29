---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_ITEM_TRIGGER_FROM_ENTITY

```c
// 0x6ABE55C01B13BF23
void _AUDIO_ASSET_ITEM_TRIGGER_FROM_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1890",
 "calls": 108,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item, entity): 144864ce0 pushes the entity and sets one-shot flag +0x34; the address run around shipped _AUDIO_ASSET_ITEM_CREATE (4bf1540) is a 3x3 grid in name order: ACTIVATE_FROM_ENTITY 79D1 < (FRONTEND D248) < FROM_POSITION EC81 < CREATE < DEACTIVATE_FROM_ENTITY CF10 < FROM_FRONTEND F312 < FROM_POSITION 5BCD < (28BB, 3E1B) < TRIGGER_FROM_ENTITY 6ABE < FROM_FRONTEND 1D78 < FROM_POSITION 1D71 <"
}
```
