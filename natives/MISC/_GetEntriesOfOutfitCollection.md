---
ns: MISC
aliases: ["_GET_ENTRIES_OF_KIT_COLLECTION"]
confidence: rage.tools estimate low
---
## _GET_ENTRIES_OF_OUTFIT_COLLECTION

```c
// 0xF58B6C49DED21EFB
BOOL _GET_ENTRIES_OF_OUTFIT_COLLECTION(int p0, Any* p1);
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
 "estimate": "MISC::_GET_ENTRIES_OF_OUTFIT_COLLECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Fills a script array of class 0x6DDABCF4A2420781 (ItemKitData) from a collection lookup and returns success; one call site in shared.cs keeps the array on true. Noun is a guess."
}
```
