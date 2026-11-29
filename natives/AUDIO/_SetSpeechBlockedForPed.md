---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_SPEECH_BLOCKED_FOR_PED

```c
// 0xEF70C8D858ADD389
void _SET_SPEECH_BLOCKED_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF9530",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_SPEECH_BLOCKED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c02bd0: ped speech component (144fa1860) +0xe50 bit 4 = arg; used with STOP_PED_SPEAKING and DISABLE_PED_PAIN_AUDIO; the bit's meaning is a guess"
}
```
