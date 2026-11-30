---
ns: MAP
aliases: ["_BLIP_COPY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _BLIP_CLONE

```c
// 0x5733B712B1BCAFC1
int _BLIP_CLONE(int blipId);
```

## Parameters
* **blipId**:

## Return value

## Research
```json
{
 "rva": "0x044BC3B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Looks up a blip by id in the blip manager (140c1a850), creates a new blip from its style via the _BLIP_ADD_FOR_STYLE creator, copies its sprite (SET_BLIP_SPRITE helper) and returns a script handle for the new blip (0 if none). Copy reading inferred. | third blind reading agrees: _BLIP_CLONE"
}
```
