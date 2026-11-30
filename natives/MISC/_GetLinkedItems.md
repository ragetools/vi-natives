---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LINKED_ITEMS

```c
// 0x004F03956E95666E
Entity _GET_LINKED_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2360",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LINKED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce1ec0: binary-searches table 0x1492dfb80 (+0xa8 list, 0x18-byte entries, shared with _GET_LOCATION_BLIP_COORDS) and returns a 2-cell span {data, count, stride 0x10}; scripts read its length. Noun a guess."
}
```
