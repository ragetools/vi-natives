---
ns: GRAPHICS
aliases: ["_UPDATE_ENTITY_PALETTE_PRESET"]
confidence: rage.tools exe-ghidra-medium
---
## _UPDATE_BINK_MOVIE_ON_ENTITY

```c
// 0xB385BE27CFC70B7A
BOOL _UPDATE_BINK_MOVIE_ON_ENTITY(Entity p0, int slot, int binkMovie);
```

## Parameters
* **p0**:
* **slot**:
* **binkMovie**:

## Return value

## Research
```json
{
 "rva": "0x03C17E40",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Resolves entity, converts arg3 through the bink handle table (140dc57f0, shared with DRAW_BINK_MOVIE etc.), -1 clears, then writes entity slot; shared.cs passes movie or -1 per screen model; sibling of E309/8355.",
 "estimate": "ENTITY::_UPDATE_ENTITY_PALETTE_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot, preset 0..7 or -1) -> 1413eb740: preset index -> hash table DAT_14ab42de0+0x60 (140dc57f0, 8 entries, -1 -> 0), then 141a01960 under lock 0x147663cc0 writes the slot; returns whether the preset exists; scripts reset with -1 next to 0xB89B3E498232E254 and AE2E; PALETTE is a guess; sorts UNREGISTER_SCRIPT.. < x < UPDATE_PARTICLE_FX_LOOPED_ALPHA (true name of SET_PARTIC"
}
```
