---
ns: MISC
aliases: ["GET_SCRIPTED_CAM_DIRECTION"]
confidence: rage.tools estimate low
---
## _GET_ASSOCIATED_SOCIAL_TAGS

```c
// 0x6CE28DBD0B767812
Entity _GET_ASSOCIATED_SOCIAL_TAGS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2EB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_ASSOCIATED_SOCIAL_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> span {ptr, count, stride 4} from the index DAT_1492dfb90+0x38; only a native.cs wrapper next to the 0x205E/0xB7C4 wrappers. Third list of the same singleton; noun a guess."
}
```
