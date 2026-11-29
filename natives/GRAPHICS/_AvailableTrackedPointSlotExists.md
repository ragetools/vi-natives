---
ns: GRAPHICS
aliases: ["BEGIN_CREATE_MISSION_CREATOR_PHOTO_PREVIEW"]
confidence: rage.tools exe-behaviour-medium
---
## _AVAILABLE_TRACKED_POINT_SLOT_EXISTS

```c
// 0x9A94E2D4E005DF1F
BOOL _AVAILABLE_TRACKED_POINT_SLOT_EXISTS();
```

## Return value

## Research
```json
{
 "rva": "0x03C05C70",
 "calls": 168,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "0 args -> bool: tracked-point pool DAT_1484055b0 count +0xc != capacity +0x10 (the pool CREATE_TRACKED_POINT allocates from via FUN_140f3ae40); called before CREATE_TRACKED_POINT/SET_TRACKED_POINT_INFO; bracket ATTACH_ENTITY_TO_ENTITY..BEGIN_TAKE_HIGH_QUALITY_PHOTO forces an AT..B name and no list name fits",
 "scripthook_vi_guess": "BEGIN_CREATE_MISSION_CREATOR_PHOTO_PREVIEW",
 "scripthook_vi_confidence": "inferred-medium"
}
```
