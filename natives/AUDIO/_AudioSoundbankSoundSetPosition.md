---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_SOUNDBANK_SOUND_SET_POSITION

```c
// 0xB05553D0CDF5D425
void _AUDIO_SOUNDBANK_SOUND_SET_POSITION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2240",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(sound, vector): FUN_144c0e890 indexes the F pool and FUN_1448628c0 stores the vector at +0x50 and pushes it to the playing voice; sorts _AUDIO_SOUNDBANK_SOUND_PLAY < 0x7D02 < x < _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT"
}
```
