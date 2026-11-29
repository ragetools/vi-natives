---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_LOAD

```c
// 0xA8423A60990371F0
void _AUDIO_SOUNDBANK_LOAD(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF1F20",
 "calls": 71,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bank): FUN_145e90050 indexes the E pool and calls FUN_140a7df00(bank), the bank load request of the subsystem map; 71 calls; sorts _AUDIO_SOUNDBANK_IS_LOADED < x < 0x0640 < _AUDIO_SOUNDBANK_SOUND_CREATE"
}
```
