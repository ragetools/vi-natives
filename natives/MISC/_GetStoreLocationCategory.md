---
ns: MISC
aliases: ["_GET_TYPE_OF_LOCATION_BLIP"]
confidence: rage.tools estimate low
---
## _GET_STORE_LOCATION_CATEGORY

```c
// 0xF3D1E646C85D1103
Hash _GET_STORE_LOCATION_CATEGORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3380",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STORE_LOCATION_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the 0xd0-byte location map at DAT_149e25078, returns definition(+8)->+0x10->+0x34, else 0; scripts switch on 1/3 and call 0x9F42 for type 1; args are business location hashes. Noun guessed."
}
```
