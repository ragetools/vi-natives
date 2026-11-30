---
ns: STREAMING
aliases: ["REQUEST_COLLISION_FOR_MODEL", "_REQUEST_FACIAL_CLIP_SET"]
confidence: rage.tools estimate low
---
## _REQUEST_CUT_FILE

```c
// 0x8C866061FC2240D2
void _REQUEST_CUT_FILE(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04469EE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_REQUEST_CUT_FILE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) same DAT_14ab73ae8 map, requests registry resource type 0x28 via vf98 when not resident (helpers shared with REQUEST_IPL_HASH); script loops if(!0xAA54(h)) request(h); sorts REQUEST_COLLISION_AT_COORD < x < REQUEST_IPL_HASH; noun guessed",
 "scripthook_vi_guess": "REQUEST_COLLISION_FOR_MODEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
