---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_IS_PLAYING

```c
// 0xCC76678D9B79D22D
BOOL _AUDIO_SOUNDBANK_SOUND_IS_PLAYING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF2080",
 "calls": 118,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(sound) -> bool: 1458625c0 on the 100 x 0xa0 bank-sound pool 14aa4e820 returns true when the live sound exists and (+0xfe & 3) == 2 or +0xf7 bit 2; scripts call shipped _AUDIO_SOUNDBANK_SOUND_STOP (39C7) exactly when it returns true and 8EC3 (play) when it returns false; sorts after shipped _AUDIO_SOUNDBANK_SOUND_CREATE (EA8B, 4bf1fc0) and before F705, 8EC3"
}
```
