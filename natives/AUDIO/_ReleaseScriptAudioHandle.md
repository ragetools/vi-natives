---
ns: AUDIO
confidence: rage.tools estimate low
---
## _RELEASE_SCRIPT_AUDIO_HANDLE

```c
// 0xD3DCFAF693C353C9
void _RELEASE_SCRIPT_AUDIO_HANDLE(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7BA0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_RELEASE_SCRIPT_AUDIO_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c04860: builds a command object (vtable 0x1466e5670) holding the 64-bit arg, arg2 and the current script id (thread +0x348) and queues it (142f71d50, audio-scene code); sorts after REGISTER_SCRIPT_WITH_AUDIO"
}
```
