---
ns: MISC
aliases: ["_REMOVE_PERSCHAR_OUTFIT"]
confidence: rage.tools estimate low
---
## _REMOVE_OUTFIT_COLLECTION_TAGGED_ITEMS

```c
// 0xE5F19E66941F1B31
void _REMOVE_OUTFIT_COLLECTION_TAGGED_ITEMS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8F230",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_OUTFIT_COLLECTION_TAGGED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "for each of a fixed 3-hash category list (141d8e300) removes collection items of that kit type under the outfit lock (141ad8ab0); with toggle also applies a second pass; scripts call it on a collection when ped has 0x00636E10"
}
```
