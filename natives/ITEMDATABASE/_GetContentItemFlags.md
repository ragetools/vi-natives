---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_CONTENT_ITEM_FLAGS

```c
// 0xC2FB115B1654CE7E
Hash _GET_CONTENT_ITEM_FLAGS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82540",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_CONTENT_ITEM_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: turns the guid into a 64-bit key, looks it up in the hash map at 14a922c08 and returns the entry's u32 at +0x24. Scripts test bits 0x100, 0x8000, 0x10000 after _IS_VALID_GUID."
}
```
