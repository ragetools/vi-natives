---
ns: MISC
aliases: ["_REMOVE_EXTENSION_FROM_SCRIPT_AREA"]
confidence: rage.tools estimate low
---
## _REMOVE_AREA_EXTENSION

```c
// 0x5620AB87BC663474
void _REMOVE_AREA_EXTENSION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A340",
 "calls": 318,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_AREA_EXTENSION",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1dcc0: gets the area, finds its extension type 0xd, removes it from the extension list, destroys it and refreshes the area shape; scripts call it on _TAG_GET_AREA results during cleanup."
}
```
