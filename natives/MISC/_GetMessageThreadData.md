---
ns: MISC
aliases: ["_GET_LOCATION_DATA"]
confidence: rage.tools estimate low
---
## _GET_MESSAGE_THREAD_DATA

```c
// 0x83680C18D6BD6BBF
Any _GET_MESSAGE_THREAD_DATA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2490",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_MESSAGE_THREAD_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash,&found) -> 4-cell record from 0x28-byte sorted entries at DAT_1492dfb80+0x10, default DAT_1492dfe48; scripts feed its field to 0xE673 (character list incl. partner) and derive a 0x85CF message key from it. Thread noun guessed."
}
```
