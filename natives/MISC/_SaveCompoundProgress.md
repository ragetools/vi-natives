---
ns: MISC
aliases: ["SAVE_GALLERY_PHOTO_TO_SLOT"]
confidence: rage.tools estimate low
---
## _SAVE_COMPOUND_PROGRESS

```c
// 0xFA642BD906057434
void _SAVE_COMPOUND_PROGRESS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C120F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SAVE_COMPOUND_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, key): in the compound module (142afa460/550) sets a ushort level clamped to the record max (+0x10), sends a type-2 changed event and a type-3 event when it reaches/leaves the max. One call; noun guessed."
}
```
