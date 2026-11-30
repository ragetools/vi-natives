---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_HASH

```c
// 0x15A1B2441A62C3A7
Hash _GET_INSTANCE_ITEM_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83580",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: instance pool 14a922ec8, returns record +4 u32, 0 when the handle is stale. gamemodes calls it just before headerdata.func_1E8316 with the same instance."
}
```
