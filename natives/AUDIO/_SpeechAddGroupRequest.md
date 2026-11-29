---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SPEECH_ADD_GROUP_REQUEST

```c
// 0xA029C510F280295A
void _SPEECH_ADD_GROUP_REQUEST(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF9900",
 "calls": 1311,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_SPEECH_ADD_GROUP_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id 1..0x60, mode, bool): 142aaa0f0 adds or updates {id,mode,bool} in the calling script's audio slot list (141977150/120, slot+0x198, the same slot SET_AUDIO_FLAG 0B98 uses) and links the global per-id list DAT_14aa27210[id]; usually (22|2|34|37,3,1) beside _PED_APPLY_SPEECH_RELATIONSHIP and SET_AUDIO_FLAG; what the ids index was not found; bracket SKIP_TO_NEXT_SCRIPTED_CONVERSATI"
}
```
