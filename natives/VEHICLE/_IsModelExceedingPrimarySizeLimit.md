---
ns: VEHICLE
aliases: ["IS_MODEL_REQUESTED"]
confidence: rage.tools estimate low
---
## _IS_MODEL_EXCEEDING_PRIMARY_SIZE_LIMIT

```c
// 0x16B21D1D1304863F
BOOL _IS_MODEL_EXCEEDING_PRIMARY_SIZE_LIMIT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F8F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_MODEL_EXCEEDING_PRIMARY_SIZE_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(model)->bool: vehicle model info (type 5) bbox extents compared with the size limits at 147bd5b30/147bd5b38 (142b23620); CB82 is the same test with 147bd5b20; nouns guessed"
}
```
