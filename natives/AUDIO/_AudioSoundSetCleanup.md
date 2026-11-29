---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUND_SET_CLEANUP

```c
// 0xDD9CFCED8AC3AD81
void _AUDIO_SOUND_SET_CLEANUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF19C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(set idx): FUN_145e900d0 frees slot idx<4 of sound-set pool A (DAT_14aa526a0, 0x48) through the shared release thunk_FUN_1415183f0; script wrapper nulls f_10 and sets the handle to -1 after it; every pool's release (4FFB, EF18, DD9C, EA13, 8CEF, 0640) sits directly before its _CREATE, so the verb must sort below CREATE; CLEANUP is my word"
}
```
