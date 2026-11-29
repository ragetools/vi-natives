---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_DIALOGUE_HISTORY

```c
// 0x812D762A67DFAAF8
void _CLEAR_DIALOGUE_HISTORY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF29F0",
 "calls": 163,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash): 142aa7230 on the conversation manager DAT_14ab739c0 removes history entries whose second key (+4) equals the argument and invalidates them (+8 = -1, +0x20 = 0), the same lists CLEAR_CONVERSATION_HISTORY (141a76170, all entries) and the conversation-id variant (142aa70f0, key +0) clear; scripts pass a literal hash (0x0C02CAE6); must sort above CLEAR_CONVERSATION_HISTORY, so not a _FOR_ suff"
}
```
