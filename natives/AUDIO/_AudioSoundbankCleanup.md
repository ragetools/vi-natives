---
ns: AUDIO
aliases: ["AUDIO_ZONE_CLEAR"]
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_SOUNDBANK_CLEANUP

```c
// 0x8CEF1452C8BFAFA2
void _AUDIO_SOUNDBANK_CLEANUP(int soundbank);
```

## Parameters
* **soundbank**:

## Research
```json
{
 "rva": "0x04BF1E10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Decrements the refcount of a soundbank slot (40 x 0x68 pool) through the shared release helper; called from the destructor of the object whose handle came from _AUDIO_SOUNDBANK_CREATE.",
 "estimate": "AUDIO::AUDIO_ZONE_CLEAR",
 "estimate_confidence": "low"
}
```
