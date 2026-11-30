---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _INTERRUPT_SCRIPTED_CONVERSATION

```c
// 0xA3A3D0595FE75ED1
void _INTERRUPT_SCRIPTED_CONVERSATION(int conversationId, Ped p1, Hash context, Hash voice, int flags, BOOL p5, BOOL p6, BOOL p7);
```

## Parameters
* **conversationId**:
* **p1**:
* **context**:
* **voice**:
* **flags**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x04BF5140",
 "calls": 2,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "Finds the conversation (142aa6c00), builds a line entry with the ped, a context hash and a voice (scripts pass Hash(\"mattia\")) and three bools, and inserts it into the running conversation; sorts before IS_AMBIENT_SPEECH_PLAYING | third blind reading agrees: _INTERRUPT_SCRIPTED_CONVERSATION"
}
```
