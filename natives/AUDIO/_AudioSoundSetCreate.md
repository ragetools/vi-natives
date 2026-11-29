---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_CREATE

```c
// 0x4B41572D497CC750
int _AUDIO_SOUND_SET_CREATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF1A10",
 "calls": 109,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> slot: 144c0f6e0 finds or creates a slot in the 4 x 0x48 pool at 14aa526a0 keyed by hash; the resolved object is a sorted (name hash -> sound) table (count +0xd, 8-byte entries +0x11) that the sound play path (1448630d0, 144863200) binary-searches, i.e. a sound set; scripts pass the result to 89D2"
}
```
