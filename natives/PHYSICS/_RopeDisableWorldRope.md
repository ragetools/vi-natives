---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_DISABLE_WORLD_ROPE

```c
// 0x450A1E803F60E50E
void _ROPE_DISABLE_WORLD_ROPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04461640",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_DISABLE_WORLD_ROPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): 144480140(*DAT_14ab6c900, hash, 0, 0) -> 142e7cd90 on the global rope manager; compound script calls 0x1B66(hash, 1) or this for the same hashes (0xF2FBC554, 0x83F4BCD4); hash-keyed rope definitions (worldropedefinitions) are the inference"
}
```
