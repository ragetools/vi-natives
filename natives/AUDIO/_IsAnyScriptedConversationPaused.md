---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _IS_ANY_SCRIPTED_CONVERSATION_PAUSED

```c
// 0xA284EF8E7B88B751
BOOL _IS_ANY_SCRIPTED_CONVERSATION_PAUSED(BOOL thisScriptOnly);
```

## Parameters
* **thisScriptOnly**:

## Return value

## Research
```json
{
 "rva": "0x04BF5400",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Over the conversation list (+0xA58, count +0xB78): any with state +0x19C == 7, or state < 6 with flag 0x20 at +0x218, optionally owned by the calling thread (+0x1C4); scripts test it beside the any-conversation checks | blind second reading: _IS_ANY_SCRIPTED_CONVERSATION_PENDING"
}
```
