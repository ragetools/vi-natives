---
ns: PLAYER
confidence: rage.tools estimate medium
---
## _GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME

```c
// 0xDC3E99DC717BEE65
unsigned int _GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME(unsigned int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C095F0",
 "calls": 179,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS < GET_DEADEYE_ABILITY_DEPLETION_DELAY < GET_DEFAULT_SCRIPT_RENDERTARGET_RENDER_ID < GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY < GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME < GET_ENTITIES_NEAR_POINT < GET_ENTITY_ALBEDO < GET_ENTITY_ALPHA < GET_ENTITY_ANIM_CURRENT_TIME; "
}
```
