---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_NEW_SCRIPTED_CONVERSATION_WITH_DIALOGUE

```c
// 0x584C4944E94361AA
BOOL _CREATE_NEW_SCRIPTED_CONVERSATION_WITH_DIALOGUE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF32A0",
 "calls": 246,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(conversationId, dialogueHash) -> bool: 144c0c4f0 creates the conversation in DAT_14ab739c0 with 142aa6350 (dialogueHash looked up in the loaded dialogue dictionaries by 142aa5d00) and stamps the owner thread (+0x1c4), or returns true when it already exists and this script owns it; CREATE_NEW_SCRIPTED_CONVERSATION(id) is the sibling 4249(id, 0) two handlers later"
}
```
