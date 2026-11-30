---
ns: STREAMING
aliases: ["_IS_SYNCED_PED_ENTRY_READY"]
confidence: rage.tools estimate low
---
## _IS_STREAMED_PED_REQUEST_LOADED

```c
// 0x80B98DC511564F4E
BOOL _IS_STREAMED_PED_REQUEST_LOADED(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF6B30",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "STREAMING::_IS_STREAMED_PED_REQUEST_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "144c06280: ped component list of 0x2c-byte entries keyed by hash; true when the entry exists and all its asset lists are ready (140d8a6f0); scripts call 0x8E9AFE80(ped, hash, vehicle, ...) to add it when false"
}
```
