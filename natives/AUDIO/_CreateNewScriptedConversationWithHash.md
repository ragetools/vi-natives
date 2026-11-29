---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_NEW_SCRIPTED_CONVERSATION_WITH_HASH

```c
// 0x424921CA61574C02
BOOL _CREATE_NEW_SCRIPTED_CONVERSATION_WITH_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF3300",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(conversation id, hash) -> bool: FUN_144c0c4f0 finds the conversation in DAT_14ab739c0 and returns true when this thread owns it (+0x1c4), else creates it with (id, hash) through FUN_142aa6350 and records the thread; per the subsystem map CREATE_NEW_SCRIPTED_CONVERSATION(id) wraps it with 0; scripts pass 0x14EA4D44; sorts _CREATE_NEW_SCRIPTED_CONVERSATION_WITH_DIALOGUE < x < CREATE_NEW_SCRIPTED_CO"
}
```
