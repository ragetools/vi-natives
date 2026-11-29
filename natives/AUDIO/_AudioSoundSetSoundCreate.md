---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_SOUND_CREATE

```c
// 0x89D2DB8B713E6164
int _AUDIO_SOUND_SET_SOUND_CREATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF1B10",
 "calls": 140,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(soundSetSlot, hash) -> slot: 144c0f600 -> 1448634d0 allocates in the 16 x 0x80 pool at 14aa52808 with the set as parent; scripts call it on 4B41's result with a sound hash, then 313C"
}
```
