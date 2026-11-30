---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SPEECH_UPDATED_THIS_FRAME_FOR_PED

```c
// 0xA4426235FB123C00
BOOL _IS_SPEECH_UPDATED_THIS_FRAME_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6AB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SPEECH_UPDATED_THIS_FRAME_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "144c062e0: true when no ped/no speech component, else frame counter 14abbef44 - component +0x90 < 2; called after _GET_STATUS_OF_SCRIPTED_PED_AMBIENT_SPEECH == 3"
}
```
