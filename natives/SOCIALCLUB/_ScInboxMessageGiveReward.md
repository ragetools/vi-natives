---
ns: SOCIALCLUB
confidence: rage.tools exe-behaviour-medium
---
## _SC_INBOX_MESSAGE_GIVE_REWARD

```c
// 0xA1ECCE88F4CC110F
BOOL _SC_INBOX_MESSAGE_GIVE_REWARD(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C16830",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(message Guid) -> result: find the message (143240090), read its reward (14323d750), apply 142931860(14154c9a0(), &reward, 0); on success 142afea70(DAT_14aae3b70, amount) and 0; 8 when missing; the action 0x30B5 tests"
}
```
