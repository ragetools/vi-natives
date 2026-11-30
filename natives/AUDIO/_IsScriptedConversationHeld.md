---
ns: AUDIO
aliases: ["_IS_SCRIPTED_CONVERSATION_INTERRUPTED"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_SCRIPTED_CONVERSATION_HELD

```c
// 0x5BFCB7262F8CF3E0
BOOL _IS_SCRIPTED_CONVERSATION_HELD(int conversation);
```

## Parameters
* **conversation**:

## Return value

## Research
```json
{
 "rva": "0x04BF68B0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Conversation record (54-native lookup) state +0x19c == 7, or state < 6 with flag +0x218 bit 5; scripts pause a playing conversation only when false and resume it when true. PAUSED would sort past _LOADED. | adjudicated (B)",
 "scripthook_vi_guess": "IS_AUDIO_SCENE_ACTIVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
