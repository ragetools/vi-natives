---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_CHECK_SOUND_EXISTS

```c
// 0xD98399CEB2DD4D4B
BOOL _AUDIO_SOUNDBANK_CHECK_SOUND_EXISTS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF1DB0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(bank idx, hash) -> bool: pool E (DAT_14aa4d770, 40x0x68), FUN_1448629c0 binary-searches the bank's sorted hash table (+0x28) for the sound; shared.cs falls back to 0xE4DF46D5 when it is false; sorts after _AUDIO_SOUND_SET_SOUND_STOP and before the bank release 8CEF and _AUDIO_SOUNDBANK_CREATE, so CONTAINS/HAS cannot be used"
}
```
