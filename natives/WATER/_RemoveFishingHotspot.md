---
ns: WATER
aliases: ["_REMOVE_FISH_SCHOOL"]
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_FISHING_HOTSPOT

```c
// 0x0DFE70EE03F21411
void _REMOVE_FISHING_HOTSPOT(int hotspot);
```

## Parameters
* **hotspot**:

## Research
```json
{
 "rva": "0x04A8CEF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(id) removes the 0x80-byte record with matching id from array 14a4dc030 (u16 count 14a4dc038), the array _ADD_FISHING_HOTSPOT appends to and returns ids of; hightechfishing/treasurehunterplane clear the stored id",
 "estimate": "MISC::_REMOVE_FISH_SCHOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle) -> 142e665b0: removes the entry whose id (+0x74) matches from array DAT_14a4dc030 (u16 count +0x38, 0x80 stride); the handle comes from 0x0DFE90FD03F21411(coords, 1.0, 6.0), created after ADD_EXPLOSION in hightechfishing; that creator is only estimated as a fish school"
}
```
