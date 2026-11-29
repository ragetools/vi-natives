---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_GET_WORLD_ROPES

```c
// 0xDD43AF1BE485C025
BOOL _ROPE_GET_WORLD_ROPES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044618A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PHYSICS::_ROPE_GET_WORLD_ROPES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &array) -> bool: 14447fc70 on the global manager *DAT_14ab6c900, then on 142e7e930(); compound script caches the arrays for 0xF2FBC554 / 0x83F4BCD4, the hashes it enables with 0x1B66"
}
```
