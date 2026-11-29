---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ENTRIES_OF_KIT_COLLECTION

```c
// 0xF58B6C49DED21EFB
BOOL _GET_ENTRIES_OF_KIT_COLLECTION(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E854E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ENTRIES_OF_KIT_COLLECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int16 collection, &array) -> bool: 142778aa0 + 1427a39f0 fill an ItemKitData[] (type 0x6DDABCF4A2420781); read after 7CB2's task completes; after _GET_ENTITY_FROM_ITEM, before _GET_EQUIPPED_OUTFIT_FOR_PED"
}
```
