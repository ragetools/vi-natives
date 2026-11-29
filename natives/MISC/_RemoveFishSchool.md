---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_FISH_SCHOOL

```c
// 0x0DFE70EE03F21411
void _REMOVE_FISH_SCHOOL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8CEF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_FISH_SCHOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle) -> 142e665b0: removes the entry whose id (+0x74) matches from array DAT_14a4dc030 (u16 count +0x38, 0x80 stride); the handle comes from 0x0DFE90FD03F21411(coords, 1.0, 6.0), created after ADD_EXPLOSION in hightechfishing; that creator is only estimated as a fish school"
}
```
