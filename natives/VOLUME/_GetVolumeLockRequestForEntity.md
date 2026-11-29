---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _GET_VOLUME_LOCK_REQUEST_FOR_ENTITY

```c
// 0xBE72557D090ABB82
unsigned int _GET_VOLUME_LOCK_REQUEST_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A876D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> int: CDynamicEntity (0xB1389614), 141a8e7f0 lookup; scripts pass the result to _RELEASE_LOCK_VOLUME and compare it with their stored lock id before 0x46D70CF796A253D2 (attach entity to lock); between _GET_VOLUME_LOCK_REQUEST_FAILURE_REASON and _STATUS"
}
```
