---
ns: GRAPHICS
confidence: rage.tools estimate medium
---
## _ANIMPOSTFX_PLAY_TAG

```c
// 0x4750A74C6472A2B3
void _ANIMPOSTFX_PLAY_TAG(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0FC80",
 "calls": 402,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ANIMPOSTFX_PLAY_TAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among NUM_PIXELS_VISIBLE_AT_TRACKED_POINT < PIN_CLOSEST_MAP_ENTITY < PIN_MAP_ENTITY < PLACE_ENTITY_ON_GROUND_PROPERLY < ANIMPOSTFX_PLAY_TAG < ANIMPOSTFX_PRELOAD_POSTFX_BY_STACKHASH < PROCESS_ENTITY_ATTACHMENTS < QUERY_ENTITY_ATTACHED_AT_SLOT < QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS; "
}
```
