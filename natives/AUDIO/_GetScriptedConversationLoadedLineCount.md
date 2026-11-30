---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _GET_SCRIPTED_CONVERSATION_LOADED_LINE_COUNT

```c
// 0x51CEE2CDCBA34CD2
int _GET_SCRIPTED_CONVERSATION_LOADED_LINE_COUNT(int conversationId);
```

## Parameters
* **conversationId**:

## Return value

## Research
```json
{
 "rva": "0x04BF4B70",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Conversation record (142aa6c00) +0x108 data word +0x28; -1 without a conversation, 0 when not loaded; sorts between 0x2623 and _GET_SCRIPTED_CONVERSATION_NUM_LINES | blind second reading: _GET_SCRIPTED_CONVERSATION_LINE_COUNT"
}
```
