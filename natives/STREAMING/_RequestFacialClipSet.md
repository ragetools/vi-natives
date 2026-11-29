---
ns: STREAMING
aliases: ["REQUEST_COLLISION_FOR_MODEL"]
confidence: rage.tools estimate low
---
## _REQUEST_FACIAL_CLIP_SET

```c
// 0x8C866061FC2240D2
void _REQUEST_FACIAL_CLIP_SET(unsigned int p0);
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
 "estimate": "STREAMING::_REQUEST_FACIAL_CLIP_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash); 14446bc00 on the same DAT_14ab73ae8 map requests resource type 0x28; script requests 0xE21B9083 then polls 0xAA54B6477A470FBA; sorts REQUEST_COLLISION_AT_COORD < x < REQUEST_IPL_HASH; noun is a guess",
 "scripthook_vi_guess": "REQUEST_COLLISION_FOR_MODEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
