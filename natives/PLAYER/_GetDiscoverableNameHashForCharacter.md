---
ns: PLAYER
aliases: ["_GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_DISCOVERABLE_NAME_HASH_FOR_CHARACTER

```c
// 0xDC3E99DC717BEE65
Hash _GET_DISCOVERABLE_NAME_HASH_FOR_CHARACTER(Hash modelName, int index, Hash perscharName);
```

## Parameters
* **modelName**:
* **index**:
* **perscharName**:

## Return value

## Research
```json
{
 "rva": "0x03C095F0",
 "calls": 179,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Builds a name hash from a model (1400bf810 lookup) and a perschar hash; scripts pass _GET_PERSCHAR_MODEL_NAME and the perschar name, then feed the result to _GET_HAS/_SET_PLAYER_HAS_DISCOVERED_CHARACTER_NAME_SP. Guide name is out of window.",
 "estimate": "PLAYER::_GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS < GET_DEADEYE_ABILITY_DEPLETION_DELAY < GET_DEFAULT_SCRIPT_RENDERTARGET_RENDER_ID < GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY < GET_CONSTRUCTED_DISCOVERED_CHARACTER_NAME < GET_ENTITIES_NEAR_POINT < GET_ENTITY_ALBEDO < GET_ENTITY_ALPHA < GET_ENTITY_ANIM_CURRENT_TIME; "
}
```
