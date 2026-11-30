---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_GET_ANY_ENTITY_DATA

```c
// 0x52E4BD2C3639D638
BOOL _TAG_GET_ANY_ENTITY_DATA(int tag, Hash scope, Any* outData);
```

## Parameters
* **tag**:
* **scope**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x04466490",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag,scope,&out): 142a03c90 searches ped, vehicle, prop and pickup scope lists and copies a 48-byte record to out; returns found. Scripts use it as the fallback of the 0xA84D data getter.",
 "estimate": "SCRIPT::_TAG_GET_ANY_ENTITY_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope, &out) -> 142a03c90 searches the ped +0x100, vehicle +0x118, prop +0x130, +0x1a8, weapon pickup +0x1c0 and +0x1f0 lists and copies a 48-byte record; returns found; any-type form of the _DATA getters"
}
```
