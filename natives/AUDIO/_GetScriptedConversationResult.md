---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_CONVERSATION_RESULT

```c
// 0xEABE5875CDD97EE6
unsigned int _GET_SCRIPTED_CONVERSATION_RESULT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4C30",
 "calls": 75,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c07c70 -> 1458276d0(state +0x19c, flags +0x218): states 2..5 -> flag bit 3 (0/1), 6 -> 2, 7 -> 3 or 4 by flag bit 4; scripts test == 2 (finished), 1 and 4; the raw state is _GET_SCRIPTED_CONVERSATION_STATE just after it"
}
```
