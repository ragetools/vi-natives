---
ns: SOCIALCLUB
confidence: rage.tools exe-behaviour-medium
---
## _SC_INBOX_MESSAGE_HAS_REWARD

```c
// 0x296D6A052E6AD739
BOOL _SC_INBOX_MESSAGE_HAS_REWARD(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C168F0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(message Guid) -> true when the message exists and its reward (14323d750) has an id != -1 or a non-zero amount; scripts test it before 0x30B5 and 0xA1EC (9 calls)"
}
```
