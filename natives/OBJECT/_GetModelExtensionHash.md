---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_MODEL_EXTENSION_HASH

```c
// 0xAA9383B0DA81FB6C
int _GET_MODEL_EXTENSION_HASH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13670",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_MODEL_EXTENSION_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "object ref -> archetype (+0x10) extension of type DAT_14aae388c (144e8f430) int +8, 0 when none; scripts compare it with 0x8C07A67D/0xC796BF68 and call setter 0xA63E(ref, hash, 1) when different."
}
```
