---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_CONVERSATION_NUM_LINES

```c
// 0x70389ECAE656117C
int _GET_SCRIPTED_CONVERSATION_NUM_LINES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4BD0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c07cb0: conversation record word +0x30 (-1 if none); scripts: if GET_CURRENT_SCRIPTED_CONVERSATION_LINE(c) >= 7038(c)-1 then STOP_SCRIPTED_CONVERSATION"
}
```
