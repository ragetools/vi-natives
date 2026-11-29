---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _COPY_OUTFIT_COLLECTION_TO_PERSCHAR_OUTFIT

```c
// 0xFE3B247C095DE5E5
BOOL _COPY_OUTFIT_COLLECTION_TO_PERSCHAR_OUTFIT(int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E83650",
 "calls": 51,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "1427c4bb0(charHash, collection, outfitHash): finds the 0x948 perschar record (DAT_1478aba10) by char hash, its outfit list (+0x10, 16-byte entries) by outfitHash, then copies the items of the given collection (141143140) into that stored outfit; call sites: _REQUEST_OUTFIT_COLLECTION -> fill from ped -> this(0x072B3FF4 player_jason, coll, 0xEBB951C3) -> _RELEASE_OUTFIT_COLLECTION; 0x3DB5F65A speci"
}
```
