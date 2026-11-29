---
ns: MISC
confidence: rage.tools estimate low
---
## _REQUEST_OUTFIT_PRELOAD

```c
// 0xF2713A2FA9ED06EC
Entity _REQUEST_OUTFIT_PRELOAD(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F780",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_REQUEST_OUTFIT_PRELOAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 12-byte handle: FUN_143e975a0 -> FUN_142797850(out, hash, 6, 1) looks the hash up in map DAT_14ab567b8 (0x20-byte entries, FUN_1414739b0) and creates a type-6 request (FUN_145815860); 0 gives the invalid handle DAT_14aaeb6ec; yardsale calls it on lists of global hashes and drops the result (prefetch); type 6 matches the outfit collection type only by number; after 0x0D705"
}
```
