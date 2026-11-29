---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_UI_BLIP_STYLE_FOR_LOCATION

```c
// 0x9F423A432B425A7F
unsigned int _GET_UI_BLIP_STYLE_FOR_LOCATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD33E0",
 "calls": 39,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_UI_BLIP_STYLE_FOR_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (location hash) -> hash: thunk_FUN_142f6be40(hash, 1) = FUN_1455b8f30(location record, &out), else record +0x10; literal locations 0x57DB8C4C, 0xB9A62751; result used beside DOES_BLIP_EXIST/_BLIP_ADD_FOR_STYLE; meaning unresolved"
}
```
