---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_GET_TAG_HASHES

```c
// 0x30C707A4C482EF90
Any _TAG_GET_TAG_HASHES(int tag, int scope);
```

## Parameters
* **tag**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x044679F0",
 "calls": 34,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(tag,scope) -> span {ptr,count} from 141817e90 (shared with _TAG_GET_TAG_HASHES_OF_ENTITY, _TAG_IS_IN_LABEL); scripts iterate the label hashes and pass it as a filter. Prefix of the neighbour, sorts after it.",
 "estimate": "SCRIPT::_TAG_GET_TAG_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> 16 bytes {ptr, u16 count, 4} from 141817e90(mgr, tag, scope, 0); scripts iterate it for label hashes (0x05C27EF8 -> vehicle lights on) and pass it as filter f_10 to _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER; sorts before _TAG_GET_TRAIN"
}
```
