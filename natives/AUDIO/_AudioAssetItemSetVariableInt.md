---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_ASSET_ITEM_SET_VARIABLE_INT

```c
// 0x3E1B167E817C02B3
void _AUDIO_ASSET_ITEM_SET_VARIABLE_INT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF1840",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item,hash,int): FUN_144c0f8e0 indexes asset-item pool D (DAT_14aa53888, 32 x 0x60) and calls FUN_144864d70(item+0x28,hash,int) = vfunc +0x88, while _AUDIO_ASSET_ITEM_SET_VARIABLE_FLOAT (FUN_144c0f940) calls FUN_144864d50 = vfunc +0x90 on the same object; sits between SET_VARIABLE_FLOAT and _AUDIO_ASSET_ITEM_TRIGGER_FROM_ENTITY; scripts pass an item from _AUDIO_ASSET_ITEM_CREATE"
}
```
