---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SPEECH_UPDATED_THIS_FRAME_FOR_PED

```c
// 0xA4426235FB123C00
BOOL _IS_SPEECH_UPDATED_THIS_FRAME_FOR_PED(Entity p0);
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
 "estimate_evidence": "confidence:low: (ped) -> 144c062e0: true when no ped or no component, else (frame DAT_14abbef44 - component(145009180 on +0x9c)+0x90) < 2; called near _PLAY_SOUND_FROM_SCRIPTED_PED_AMBIENT_SPEECH; component identity not proven; sorts IS_SCRIPTED_SPEECH_PLAYING < x < _IS_TRANSPORT_EMPTY"
}
```
