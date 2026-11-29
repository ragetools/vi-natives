---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_CONVERSATION_TIME_REMAINING

```c
// 0xE70B727DD6A7A614
int _GET_SCRIPTED_CONVERSATION_TIME_REMAINING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF2CC0",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(conversation id) -> ms: finds the conversation (FUN_142aa6c00(DAT_14ab739c0)) and FUN_142aa46b0 calls the per-line helper of 0x2B5C for the last line (count +0x30, lines +0x28 stride 0xe0); scripts compare it with 750/1500 and as result <= p2 to wait for a conversation to near its end; sorts after FREEZE_MICROPHONE and before 0x2B5C"
}
```
