---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_PLAY

```c
// 0x8EC3AB43B3C128B2
void _AUDIO_SOUNDBANK_SOUND_PLAY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2140",
 "calls": 397,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(sound, &params): 145862540 sets +0x89 = !IS_PLAYING(CC76), copies the script params struct (mode f_8 0/1/2, entity or position f_C, f_28, f_44, f_48) into +0x40 and stamps the time +0x90; scripts call it only when CC76 returns false and stop with shipped _AUDIO_SOUNDBANK_SOUND_STOP; sorts IS_PLAYING < (F705) < PLAY < (7D02, B055) < shipped _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT"
}
```
