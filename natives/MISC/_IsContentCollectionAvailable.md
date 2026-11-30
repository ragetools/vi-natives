---
ns: MISC
aliases: ["IS_CONTENT_ITEM_LOCKED"]
confidence: rage.tools estimate low
---
## _IS_CONTENT_COLLECTION_AVAILABLE

```c
// 0x42123B112A826BCC
BOOL _IS_CONTENT_COLLECTION_AVAILABLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3EC0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_CONTENT_COLLECTION_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "True when the hash is a key of the hashed map DAT_1492dff90 (0x510-byte entries); scripts gate 0x0D22(id, guid) on it and fall back to -1 when false, i.e. an existence check for a content set; noun guessed"
}
```
