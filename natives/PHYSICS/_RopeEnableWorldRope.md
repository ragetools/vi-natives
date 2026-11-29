---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_ENABLE_WORLD_ROPE

```c
// 0x1B6671E00CA94D27
void _ROPE_ENABLE_WORLD_ROPE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044616F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_ENABLE_WORLD_ROPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bool): 144480140(*DAT_14ab6c900, hash, 1, bool) on the global rope manager; paired with 0x450A by compoundkoltstashhouse; DISABLE < ENABLE_ENTITY < ENABLE_WORLD holds the address order"
}
```
