---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REQUEST_PED_VOICE_CONTEXT

```c
// 0x06CF752F2E7B4B9C
void _REQUEST_PED_VOICE_CONTEXT(Entity p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF8120",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_REQUEST_PED_VOICE_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, struct{hash 0x2FA32D29, hash 0xE2A49AD6}, int) -> 144c04330: ped component +0x9c -> 14055a1d0 with {14055c560/142216360 value, the two hashes, 1, 0, int}; subsystem unidentified; sorts before RESET_PED_LAST_VEHICLE"
}
```
