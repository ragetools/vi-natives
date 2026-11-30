---
ns: AUDIO
aliases: ["AUDIO_TRIGGER_STOP"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_SOUND_SET_SOUND_CLEANUP

```c
// 0xEA1371159A8FA03D
void _AUDIO_SOUND_SET_SOUND_CLEANUP(int sound);
```

## Parameters
* **sound**:

## Research
```json
{
 "rva": "0x04BF1AC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Decrements the refcount (+0x20, recursively through +0x18) of a sound-set sound slot (16 x 0x80 pool); called from a destructor that then resets the handle to -1; shares the release path with _AUDIO_SOUND_SET_CLEANUP.",
 "estimate": "AUDIO::AUDIO_TRIGGER_STOP",
 "estimate_confidence": "low"
}
```
