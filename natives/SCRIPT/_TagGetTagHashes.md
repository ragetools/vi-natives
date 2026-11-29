---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_TAG_HASHES

```c
// 0x30C707A4C482EF90
Entity _TAG_GET_TAG_HASHES(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044679F0",
 "calls": 34,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "SCRIPT::_TAG_GET_TAG_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> 16 bytes {ptr, u16 count, 4} from 141817e90(mgr, tag, scope, 0); scripts iterate it for label hashes (0x05C27EF8 -> vehicle lights on) and pass it as filter f_10 to _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER; sorts before _TAG_GET_TRAIN"
}
```
