---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_ASSET_ITEM_SET_VARIABLE_FLOAT

```c
// 0x28BB7619BA205458
void _AUDIO_ASSET_ITEM_SET_VARIABLE_FLOAT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF17F0",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item, hash, float): FUN_144c0f940 takes the D pool item's +0x28 object and calls its vfunc +0x90 (FUN_144864d50) with the hash and the XMM2 float; literal 0x4FBB9CF3 = joaat(\"radius\") with 8.0/60.0; the soundbank family uses the same words (_AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT); sorts DEACTIVATE_FROM_POSITION < x < TRIGGER_FROM_ENTITY"
}
```
