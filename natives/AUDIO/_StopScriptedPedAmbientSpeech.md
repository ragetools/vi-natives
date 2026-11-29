---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _STOP_SCRIPTED_PED_AMBIENT_SPEECH

```c
// 0x70D3D70B236C0F6B
void _STOP_SCRIPTED_PED_AMBIENT_SPEECH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9BA0",
 "calls": 163,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(id): looks the id up in hash table DAT_14aaf2f50 (filled by _CREATE_NEW_SCRIPTED_PED_AMBIENT_SPEECH 0x9C643B9A8D1B2E3B, queried by 0xC38393964E7013EC), skips a finished one (+0x214==6) and calls FUN_140d87a10(obj,0), which stops it now; STOP_S fits STOP_CURRENT_PLAYING_SPEECH..TAKE_OWNERSHIP_OF_ANIM_SCENE"
}
```
