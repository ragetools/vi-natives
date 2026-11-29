---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_SOUND_SET_ENTITY

```c
// 0x5B7B50A4B51DBB0F
void _AUDIO_SOUND_SET_SOUND_SET_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1BC0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(set sound, entity): CEntity resolver, FUN_144862b70 writes +0x79 = 1 and the entity's pool handle (0x1ffff for none) to +0x74 without starting playback; sorts _AUDIO_SOUND_SET_SOUND_PLAY_FRONTEND < x < 0x7613 < _AUDIO_SOUND_SET_SOUND_STOP (a PLAY_FROM_ENTITY would sort before PLAY_FRONTEND)"
}
```
