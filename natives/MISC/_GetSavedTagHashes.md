---
ns: MISC
aliases: ["GET_SAVE_SLOT_INDEX"]
confidence: rage.tools estimate low
---
## _GET_SAVED_TAG_HASHES

```c
// 0x5EC56300AD7D1084
Any _GET_SAVED_TAG_HASHES();
```

## Return value

## Research
```json
{
 "rva": "0x03E87750",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_SAVED_TAG_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "0 args: collects hashes from the global list 0x1498f80b8 filtered by flag 0x10, then returns a script array of type 0xfb9ed3d410edb0d9 (the same array type as 0xEC30); native.cs stores it and checks it is non-empty."
}
```
