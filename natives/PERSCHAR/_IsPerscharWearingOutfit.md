---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_PERSCHAR_WEARING_OUTFIT

```c
// 0x3E3C457F9E0D201B
BOOL _IS_PERSCHAR_WEARING_OUTFIT(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E82870",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_PERSCHAR_WEARING_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int16 handle, hash, object) -> bool: 0x143eb94c0 rejects handle -1 or zero args, looks the hash up in the object (0x140dddf80) or 0x143e22fc0, builds a key (0x1427946f0, 0x1427a5500) and tests it with 0x141d8e120; scripts pass a perscharModelName; follows the earlier estimate, unverified"
}
```
