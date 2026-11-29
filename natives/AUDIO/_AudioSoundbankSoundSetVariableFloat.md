---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT

```c
// 0xEF0DACEE0FEC2E10
void _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF22A0",
 "calls": 133,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(sound, nameHash, float in XMM2): 144862940 forwards to the live sound's vt+0x18(name, value) or queues up to 3 (hash, value) pairs at +0x70; EBD4 is the same call with an integer cell"
}
```
