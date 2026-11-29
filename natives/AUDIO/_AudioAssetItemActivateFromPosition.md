---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_ASSET_ITEM_ACTIVATE_FROM_POSITION

```c
// 0xEC81D1643DB667B2
void _AUDIO_ASSET_ITEM_ACTIVATE_FROM_POSITION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1490",
 "calls": 142,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item, vector): 145b385a0 pushes the vector onto the position list +0x50, sets +0x35 and +0x37; the update runs vt+0x58 per position and sets active +0x38=1; position member of the 79D1/D248 trio, ordered after them as FROM_POSITION sorts; family noun from shipped _AUDIO_ASSET_ITEM_CREATE, verb held below CREATE by the bracket"
}
```
