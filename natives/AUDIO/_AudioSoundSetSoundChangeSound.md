---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_SOUND_CHANGE_SOUND

```c
// 0x753E0E179AB2FF0F
void _AUDIO_SOUND_SET_SOUND_CHANGE_SOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1A70",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(set sound, sound hash): FUN_144c0f690 indexes the B pool (16 x 0x80 at 0x14aa52808) and FUN_144862c30 writes the hash to +0x7c; scripts create the set sound with _AUDIO_SOUND_SET_SOUND_CREATE(set, hash) when absent and otherwise call this with the new hash; sorts _AUDIO_SOUND_SET_CREATE < x < 0xEA13 < _AUDIO_SOUND_SET_SOUND_CREATE (CHANGE < CREATE)"
}
```
