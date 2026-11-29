---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPEECH_RESULT_OF_SCRIPTED_PED_AMBIENT_SPEECH

```c
// 0xEB2F15F6F8C0A648
int _GET_SPEECH_RESULT_OF_SCRIPTED_PED_AMBIENT_SPEECH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4E40",
 "calls": 46,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144861d50: scripted speech id table DAT_14aaf2f50 (that of _CREATE_NEW_SCRIPTED_PED_AMBIENT_SPEECH), record+8 -> playing object +0x218, else record +0x10; scripts read it once _GET_STATUS_OF_SCRIPTED_PED_AMBIENT_SPEECH == 5, values 1/2 = success; sorts between _GET_SPEAKER_PED_IN_SCRIPTED_CONVERSATION and _GET_STATUS_OF_..."
}
```
