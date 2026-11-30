---
ns: AUDIO
aliases: ["_IS_ANY_SCRIPTED_SPEECH_PLAYING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_SCRIPTED_CONVERSATION_STOPPING

```c
// 0x52E7C592801CC7D8
BOOL _IS_ANY_SCRIPTED_CONVERSATION_STOPPING(BOOL check_time);
```

## Parameters
* **check_time**:

## Return value

## Research
```json
{
 "rva": "0x04BF54C0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Like its sibling but for state 7 with flag 0x10; scripts call both after IS_ANY_CONVERSATION_PLAYING before starting speech. | third blind reading agrees: _IS_ANY_SCRIPTED_CONVERSATION_PAUSED"
}
```
