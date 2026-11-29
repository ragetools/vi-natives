---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _IS_ANY_SCRIPTED_CONVERSATION_PLAYING

```c
// 0x6BB86CE0A5ECA795
BOOL _IS_ANY_SCRIPTED_CONVERSATION_PLAYING(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5460",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c078e0 -> 142aa6d00: any conversation in the DAT_14ab739c0 list (+0xa58, count +0xb78) with state +0x19c >= 5; arg true limits it to the current thread (+0x1c4 == FUN_144f61e80); _IS_ANY_SCRIPTED_CONVERSATION_ONGOING (142aa6c70) is the same loop without the state test"
}
```
