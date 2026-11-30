---
ns: GRAPHICS
aliases: ["_UPDATE_MAP_ENTITY_BINK_MOVIE"]
confidence: rage.tools exe-ghidra-medium
---
## _UPDATE_BINK_MOVIE_ON_MAP_ENTITY

```c
// 0xE309B60C1D5C5EFE
BOOL _UPDATE_BINK_MOVIE_ON_MAP_ENTITY(int mapEntity, int slot, int binkMovie);
```

## Parameters
* **mapEntity**:
* **slot**:
* **binkMovie**:

## Return value

## Research
```json
{
 "rva": "0x03C17ED0",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves a map entity handle (143c21b20, shared with map-entity render-target natives) then the same bink-handle slot writer as B385; scripts pass the handle from _SET_BINK_MOVIE_FROM_HASH before _ATTACH_BINK_MOVIE_TO_ENTITY_RENDER_TARGET.",
 "estimate": "GRAPHICS::_UPDATE_MAP_ENTITY_BINK_MOVIE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (map entity handle, index, int movie) -> bool: FUN_143c21b20 resolves the handle (record type 0x3d), FUN_1413eb740 converts the movie through the bink slot table (FUN_140dc57f0, -1 = none) and FUN_141a01820 binds it; the movie comes from 0x41A3B779106F0024(name hash) and stuntpromoterlaunchparty retries until it returns true; verb forced by the U-range bracket"
}
```
