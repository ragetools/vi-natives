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
 "estimate_evidence": "confidence:low: object (14133bbd0) -> 144c1fc70: archetype (144e3bfa0) extension of type DAT_14aae388c (144e8f440) +8 int; callers compare it with hashes 0x8C07A67D / 0xC796BF68 after _ANIMPOSTFX_PLAY_TAG; between _GET_MOBILE_PHONE_STATE_FOR_PED and GET_NETWORK_TIME_ACCURATE"
}
```
