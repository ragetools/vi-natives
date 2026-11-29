---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _GET_SPEAKER_VOICE_IN_SCRIPTED_CONVERSATION

```c
// 0x0982690E6B551B14
unsigned int _GET_SPEAKER_VOICE_IN_SCRIPTED_CONVERSATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF4DE0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(conv id, line) -> hash: FUN_142a991a0 reads line entry (stride 0xE0) participant +0xA8 -> voice hash +0x6C; scripts compare it with joaat(\"karim\") 0xDB158746 and loop it over _GET_SCRIPTED_CONVERSATION_NUM_LINES; sorts right after _GET_SPEAKER_PED_IN_SCRIPTED_CONVERSATION"
}
```
