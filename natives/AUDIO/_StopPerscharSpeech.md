---
ns: AUDIO
confidence: rage.tools estimate low
---
## _STOP_PERSCHAR_SPEECH

```c
// 0x965193DF5816D9E3
void _STOP_PERSCHAR_SPEECH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9B50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_STOP_PERSCHAR_SPEECH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 142442c10: rw-lock DAT_14ab45ca8 around table DAT_14ab45cb8; scripts pass 0x2D76A6BF; subsystem unidentified, name from the earlier estimate; sorts STOP_CURRENT_PLAYING_SPEECH < x < _STOP_SCRIPTED_PED_AMBIENT_SPEECH"
}
```
