---
ns: AUDIO
aliases: ["AUDIO_ZONE_FADE_OUT"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_SOUNDBANK_SOUND_CLEANUP

```c
// 0x06400395719392FD
void _AUDIO_SOUNDBANK_SOUND_CLEANUP(int sound);
```

## Parameters
* **sound**:

## Research
```json
{
 "rva": "0x04BF1F70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Decrements the refcount of a soundbank-sound slot (100 x 0xA0 pool, the one _AUDIO_SOUNDBANK_SOUND_* use) via the shared release helper; destructor then resets the handle to -1.",
 "estimate": "AUDIO::AUDIO_ZONE_FADE_OUT",
 "estimate_confidence": "low"
}
```
