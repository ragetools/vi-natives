---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_PED_SPEECH_FLAG_51

```c
// 0x4B847FD75D0C01AA
void _OVERRIDE_PED_SPEECH_FLAG_51(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF6FF0",
 "calls": 60,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_PED_SPEECH_FLAG_51",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c05c00: same component +0xe48 bit 51 = !arg (pair of 0F03, next bit); stunt and vehicle scripts pass 0 then 1"
}
```
