---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_PLAY_TAG"]
confidence: rage.tools exe-ghidra-medium
---
## _PLAY_ANIMPOSTFX_STACKHASH

```c
// 0x4750A74C6472A2B3
void _PLAY_ANIMPOSTFX_STACKHASH(Hash effect);
```

## Parameters
* **effect**:

## Research
```json
{
 "rva": "0x03C0FC80",
 "calls": 402,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "calls the postfx play routine (shared with _PLAY_POSTFX) with type 0x14, strength 1.0; scripts call it after _ANIMPOSTFX_IS_STACKHASH_PLAYING==0 and before _ANIMPOSTFX_SET_STRENGTH; renamed from _ANIMPOSTFX_PLAY_TAG to fit the Play* window",
 "estimate": "GRAPHICS::_ANIMPOSTFX_PLAY_TAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among NUM_PIXELS_VISIBLE_AT_TRACKED_POINT < PIN_CLOSEST_MAP_ENTITY < PIN_MAP_ENTITY < PLACE_ENTITY_ON_GROUND_PROPERLY < ANIMPOSTFX_PLAY_TAG < ANIMPOSTFX_PRELOAD_POSTFX_BY_STACKHASH < PROCESS_ENTITY_ATTACHMENTS < QUERY_ENTITY_ATTACHED_AT_SLOT < QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS; "
}
```
