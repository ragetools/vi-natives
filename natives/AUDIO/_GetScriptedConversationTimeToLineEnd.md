---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_CONVERSATION_TIME_TO_LINE_END

```c
// 0x2B5C25E06CA24269
int _GET_SCRIPTED_CONVERSATION_TIME_TO_LINE_END(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2D20",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(conversation id, line) -> ms: FUN_142aa4630 returns FUN_140add8c0(line entry, conv+0x1bc) minus (int)conv+0x1e0, 0 when the conversation is not playing or the line is out of range; called with GET_CURRENT_SCRIPTED_CONVERSATION_LINE and compared > 1000; sorts after 0xE70B and before PLAY_PAIN"
}
```
