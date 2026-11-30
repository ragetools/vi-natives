---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SCRIPTED_CONVERSATION_IS_NEAR_END

```c
// 0x26235DCA888C4321
BOOL _GET_SCRIPTED_CONVERSATION_IS_NEAR_END(int conversationId);
```

## Parameters
* **conversationId**:

## Return value

## Research
```json
{
 "rva": "0x04BF4B10",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Conversation state +0x19C > 2 and remaining lines (count +0x28 minus current +0x56) <= threshold +0x1E4; scripts set a once-flag when it turns true; sorts before _GET_SCRIPTED_CONVERSATION_NUM_LINES | third blind reading agrees: _GET_IS_SCRIPTED_CONVERSATION_ABOUT_TO_END"
}
```
