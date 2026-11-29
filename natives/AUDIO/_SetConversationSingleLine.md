---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _SET_CONVERSATION_SINGLE_LINE

```c
// 0x46272AFABF3599A5
void _SET_CONVERSATION_SINGLE_LINE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF8830",
 "calls": 473,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(conversation id, index): conv+0x1c8 = index; the load step FUN_142a979d0 loads every entry of the root line list (+0x108, stride 0x40, cursor +0x54) when it is below 0, otherwise only entry [index]; set right after CREATE_NEW_SCRIPTED_CONVERSATION when the caller's index is above -1"
}
```
