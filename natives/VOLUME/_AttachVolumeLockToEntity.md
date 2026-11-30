---
ns: VOLUME
confidence: rage.tools exe-ghidra-consensus
---
## _ATTACH_VOLUME_LOCK_TO_ENTITY

```c
// 0x46D70CF796A253D2
void _ATTACH_VOLUME_LOCK_TO_ENTITY(int lockId, Entity p1);
```

## Parameters
* **lockId**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F0A0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(int, entity): queues {entity pool handle, id byte} (max 0x18) on the volume lock manager DAT_14a4bbff8; scripts pass a lock request id when _GET_VOLUME_LOCK_REQUEST_FOR_ENTITY differs, or the failure reason after a lock request; meaning guessed | blind second reading: _ATTACH_VOLUME_LOCK_REQUEST_TO_ENTITY"
}
```
