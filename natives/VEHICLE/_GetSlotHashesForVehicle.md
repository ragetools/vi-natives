---
ns: VEHICLE
aliases: ["GET_TOW_HOOK_POSITION"]
confidence: rage.tools estimate low
---
## _GET_SLOT_HASHES_FOR_VEHICLE

```c
// 0xF8E8A410C61F68B1
void _GET_SLOT_HASHES_FOR_VEHICLE(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85D60",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_SLOT_HASHES_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves vehicle, its item id (+0x2e0) in vehicle item table DAT_14a922f20; copies the hash (+0x20) of each entry in item list +0x2c/+0x30 into a script array; script foreach-es it. Noun guessed."
}
```
