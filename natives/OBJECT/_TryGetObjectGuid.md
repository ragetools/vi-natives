---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _TRY_GET_OBJECT_GUID

```c
// 0xEAD93914F4F2AE6F
BOOL _TRY_GET_OBJECT_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96890",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(object, &guid) -> bool: 144a99350 resolves a CObject (14133bbd0), component 144eaa5c0 and copies the 16 bytes at +0x2010/+0x2018 to the out struct; seniorvigilante reads it from its object; conflicts with 0x0D46's low name _TRY_GET_GUID_RECORD_DATA, which sorts after it by address"
}
```
