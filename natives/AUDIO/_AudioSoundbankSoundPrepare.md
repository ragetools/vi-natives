---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_SOUNDBANK_SOUND_PREPARE

```c
// 0x7D02B81E75B54F63
void _AUDIO_SOUNDBANK_SOUND_PREPARE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF21F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bank sound idx): pool F FUN_14175f340: bank not loaded (vfunc+0x20) -> request load FUN_140a7df00; else create the sound instance (FUN_1457bd190) and call its Prepare (FUN_1408404b0(inst,0,0,0)==1) storing the result in +0x88 (read by F705 'ready'); called once after creating the sound; sorts between _PLAY and _SET_POSITION"
}
```
