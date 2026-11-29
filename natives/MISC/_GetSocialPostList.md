---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SOCIAL_POST_LIST

```c
// 0x205E220513E8BBD1
Entity _GET_SOCIAL_POST_LIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2E50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_SOCIAL_POST_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 2-cell array {ptr, count, stride 4}: 142f74c50 binary-searches the second index DAT_1492dfb90 +0x50; scripts iterate the u32 members; sibling of 0xB7C4, sorts after it"
}
```
