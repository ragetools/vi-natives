---
ns: MISC
confidence: rage.tools estimate low
---
## _COMMIT_COMPOUND_SLOT_DATA

```c
// 0x80FBAA671CCD5F19
BOOL _COMMIT_COMPOUND_SLOT_DATA(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C06780",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_COMMIT_COMPOUND_SLOT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, slot 0/1, &struct) -> bool: thunk 142afab30 copies {u64, byte, byte} into record +0x38 (slot 0) or +0x48 (slot 1) via 142afaad0, false for other slots; scripts read with 5C9C, OR flag 2 and write it back; must sort before CA35 and _CONFIRM_COMPOUND_ITEM"
}
```
