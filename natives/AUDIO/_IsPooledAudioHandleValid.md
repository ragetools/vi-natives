---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_POOLED_AUDIO_HANDLE_VALID

```c
// 0x4209689154932E5E
BOOL _IS_POOLED_AUDIO_HANDLE_VALID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF65E0",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_POOLED_AUDIO_HANDLE_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145f360d0: 2-cell handle resolved through the thread's object manager (thread +0x378, 141a0d9a0) -> object +0x60, returns !byte +0x1d8 (released); the objects live in pool DAT_14aa552d8 (created by 0x9E922CE01563A2C8, peds added by 0x4ADBA08B32C26691); scripts recreate the handle when false; the object kind is unknown"
}
```
