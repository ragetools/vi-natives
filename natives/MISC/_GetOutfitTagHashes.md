---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_OUTFIT_TAG_HASHES

```c
// 0xEC3033DE5262205E
Any _GET_OUTFIT_TAG_HASHES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86B90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_OUTFIT_TAG_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "int -> record via 142b12ee0, then allocates a script array of type 0xfb9ed3d410edb0d9 and copies the record's hash list into it; gamemodes passes a HashString's hash and stores the array."
}
```
