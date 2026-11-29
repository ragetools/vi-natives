---
ns: MISC
confidence: rage.tools estimate low
---
## _RELEASE_OUTFIT_REQUEST

```c
// 0x73D9CF64D8561193
void _RELEASE_OUTFIT_REQUEST(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8EEA0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_OUTFIT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (12-byte key) -> void: 145dc35a0 jumps to 140c3c670, which under lock 0x147895a98 (next to the outfit-collection lock 0x147895ab8) finds the key in the hash map 0x147895a28 (0x110-byte groups) and releases it; scripts pass load_bytes(p0, 0xE8/0x24, 12); after _RELEASE_OUTFIT_COLLECTION"
}
```
