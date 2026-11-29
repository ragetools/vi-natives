---
ns: AUDIO
confidence: rage.tools estimate low
---
## _WAS_PED_SPEECH_CONTEXT_IN_SLOT

```c
// 0x7BC29BDDF6231CC4
BOOL _WAS_PED_SPEECH_CONTEXT_IN_SLOT(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFAB20",
 "calls": 30,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_WAS_PED_SPEECH_CONTEXT_IN_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component 0x2f (140de5ee0 by +0x9c); slot arg < 4 (stride 0x570), scans list +0x4a0/+0x4a8 for an item whose +0x10 equals the hash arg, returns found; callers pass slot 0 and hashes such as 0x2B0970E7; sits after _WARP_PED_OUT_OF_VEHICLE in the AUDIO-lock block; what the slots hold is not identified"
}
```
