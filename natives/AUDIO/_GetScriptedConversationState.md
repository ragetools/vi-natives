---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_CONVERSATION_STATE

```c
// 0x61728345F34C2E6E
int _GET_SCRIPTED_CONVERSATION_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4C90",
 "calls": 837,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(conversationId) -> int: 144c07c40 finds the conversation in DAT_14ab739c0 (142aa6c00) and returns its state +0x19c (0 when missing; 8 and 9 are treated as ended by 142aa6c00); called beside IS_SCRIPTED_CONVERSATION_PLAYING and STOP_SCRIPTED_CONVERSATION"
}
```
