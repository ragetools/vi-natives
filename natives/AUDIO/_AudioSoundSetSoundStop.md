---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_SOUND_STOP

```c
// 0x536AF9217F976D97
void _AUDIO_SOUND_SET_SOUND_STOP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF1D60",
 "calls": 161,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(sound): 14485cbf0 sets +0x7b; update 144862c40 then calls 141a18710 (stops and releases the playing sound), reset 141a186e0 clears it; last of the sound set sound methods by address"
}
```
