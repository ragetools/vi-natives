---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_NAMED

```c
// 0x9E4F889A82485E21
Any _REQUEST_OUTFIT_NAMED(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8F720",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(preset hash, cancel token, caller line) -> Task: 1414739b0(hash) looks the hash up in the outfit preset map DAT_14ab567b8 (entry: body byte +8, kit or outfit +0xc, item +0x10), 141a67880 picks a kit-item key (141a67930) or an outfit key (141a678a0), then queues it; _REQUEST_OUTFIT_PRELOAD (0xF271, low) prefetches from the same map, so it sorts before that"
}
```
