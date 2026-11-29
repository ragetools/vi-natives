---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_INT

```c
// 0xEBD41FA0EF27A74F
void _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_INT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF22F0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(sound, hash, int): FUN_144c0e7e0 indexes the F pool and reaches FUN_144862940, the voice vfunc +0x18 path of the float setter, with the value in R8D where the float twin loads XMM2; literals 0/1/5; sorts SET_VARIABLE_FLOAT < x < _AUDIO_SOUNDBANK_SOUND_STOP"
}
```
