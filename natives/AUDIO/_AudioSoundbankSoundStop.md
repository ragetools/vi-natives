---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_STOP

```c
// 0x39C7B1995522E6E6
void _AUDIO_SOUNDBANK_SOUND_STOP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2340",
 "calls": 584,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(sound, int): 14196dce0 clears the play request +0x89, stops the live sound with 1409519a0(sound, 0, int) (14485d3d0 on the external path) and clears +0x88 and +0x90; the int is passed as the stop parameter, probably a release time"
}
```
