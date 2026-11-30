---
ns: MISC
aliases: ["_GET_SOCIAL_POST_LIST"]
confidence: rage.tools estimate low
---
## _GET_ASSOCIATED_SOCIAL_POSTS

```c
// 0x205E220513E8BBD1
Entity _GET_ASSOCIATED_SOCIAL_POSTS(int p0);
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
 "estimate": "MISC::_GET_ASSOCIATED_SOCIAL_POSTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> span {ptr, count, stride 4} from the index DAT_1492dfb90+0x50; scripts iterate the u32 members and compare with literal hashes. Sibling of 0xB7C4 and 0x6CE2."
}
```
