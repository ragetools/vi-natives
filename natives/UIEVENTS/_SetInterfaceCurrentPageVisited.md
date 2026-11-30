---
ns: UIEVENTS
aliases: ["_SET_INTEREST_POINT_VISITED"]
confidence: rage.tools estimate low
---
## _SET_INTERFACE_CURRENT_PAGE_VISITED

```c
// 0xDB556AD884F1EAA1
void _SET_INTERFACE_CURRENT_PAGE_VISITED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E908E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UIEVENTS::_SET_INTERFACE_CURRENT_PAGE_VISITED",
 "estimate_confidence": "low",
 "estimate_evidence": "142b18070: while recording (0x1498f8088, set by 0xCB69) and the POI stack 0x1498f8058 is not empty, on a rising edge adds the top id to the hash set 0x1498f8090 and remembers it in 0x1498f808c; gamemodes UI"
}
```
