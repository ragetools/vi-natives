---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _IS_ANY_SCRIPTED_CONVERSATION_ONGOING

```c
// 0xF9B42C6F01A39E88
BOOL _IS_ANY_SCRIPTED_CONVERSATION_ONGOING(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF53A0",
 "calls": 122,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(bool thisScriptOnly) -> bool: 142aa6c70 on DAT_14ab739c0 returns whether the conversation count (+0xb78) is above 0, or with the flag set whether any conversation's owner thread (+0x1c4) is the calling script; sorts between IS_AMBIENT_SPEECH_PLAYING and IS_ANY_SPEECH_PLAYING (IS_ANY_CONVERSATION_PLAYING is taken)"
}
```
