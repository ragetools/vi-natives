---
ns: SCRIPT
aliases: ["_SYNC_LOAD_PENDING"]
confidence: rage.tools estimate low
---
## _SYNC_GET_SCRIPT_INSTANCE_ID

```c
// 0x573D03D9781CE434
BOOL _SYNC_GET_SCRIPT_INSTANCE_ID(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04465870",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_SCRIPT_INSTANCE_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "14447af80: resolves the current script context (144f61e80/144f61f30) and returns +0x2e8 when +0x2e0 == 0. Callers combine the value with GET_HASH_OF_THIS_SCRIPT_NAME into an identity hash, zeroing it on false."
}
```
