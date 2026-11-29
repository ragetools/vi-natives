---
ns: MAP
confidence: rage.tools estimate low
---
## _BLIP_OVERRIDE_COLOUR

```c
// 0xB8122E322D15FD34
BOOL _BLIP_OVERRIDE_COLOUR(int p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BC410",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MAP::_BLIP_OVERRIDE_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip, bool enable, int) -> bool; 1444f8a80: handle type 0x10 lookup, 1429e9cb0 writes {enabled, int} at override +0xa0 or clears it; native.cs wrappers set(blip, v) / clear(blip); which property is not shown, colour from the model; COLOUR < FLASHING < POSITION matches the address order"
}
```
