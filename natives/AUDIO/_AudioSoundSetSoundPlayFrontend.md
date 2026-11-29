---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_SOUND_PLAY_FRONTEND

```c
// 0x313C58355FADCAEA
void _AUDIO_SOUND_SET_SOUND_PLAY_FRONTEND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF1B70",
 "calls": 137,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(sound): 144862b60 sets the play request byte +0x79; update 144862c40 with no entity (+0x74 = 0x1ffff) plays through 1448630d0 (looks the hash up in the parent set and creates the sound with no position); entity variants are 5B7B and 7613; follows 89D2 in scripts"
}
```
