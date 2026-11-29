---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_LISTENER_PED_IN_SCRIPTED_CONVERSATION

```c
// 0x9170E0AFEAD12E4A
Entity _GET_LISTENER_PED_IN_SCRIPTED_CONVERSATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF4520",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(conv id, line) -> ped: FUN_142aa6c00 finds the conversation, FUN_142a991d0 takes line entry (stride 0xE0) pointer +0xB0 -> handle +0x58; every call site pairs it with _GET_SPEAKER_PED_IN_SCRIPTED_CONVERSATION on the same line (speaker voice is the +0xA8 participant, see 0982); sorts after _GET_LAST_PLAYED_SPEECH_FOR_PED, before GET_MUSIC_PLAYTIME"
}
```
