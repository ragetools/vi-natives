---
ns: PED
aliases: ["_SYNC_TRY_GET_PED_ITEMS"]
confidence: rage.tools estimate low
---
## _SYNC_TAKE_PED_QUEUED_ITEMS

```c
// 0x067B9E561DF371FB
BOOL _SYNC_TAKE_PED_QUEUED_ITEMS(Ped p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SYNC_TAKE_PED_QUEUED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "14447acc0: from the ped's record (+0x9c) allocates a managed array if empty, appends each live entry of the queue at +0xb58 (count +0xb54), then clears the queue. One caller returns on false."
}
```
