---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_NAME_HASH_OF_GUID

```c
// 0xFDE509DAE3D96C66
int _GET_NAME_HASH_OF_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84A50",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_NAME_HASH_OF_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 16-byte GUID (from _GET_SCRIPT_THREAD_GUID or System.Guid constants) -> GUID map DAT_14a922c08/c10 (0x110-byte groups), returns record +0x10 int; same map as 0x80FE (+0x30 coords), 0x4CA9 and 0xE540; noun open, sits late in the GET_MAX_AMMO..GET_NUM_ bracket"
}
```
