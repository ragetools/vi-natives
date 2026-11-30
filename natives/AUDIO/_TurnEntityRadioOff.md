---
ns: AUDIO
aliases: ["_UNDO_ENTITY_AUDIO_SETTINGS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TURN_ENTITY_RADIO_OFF

```c
// 0xE762788D92177600
BOOL _TURN_ENTITY_RADIO_OFF(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BFA550",
 "calls": 172,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bool) -> bool: sends the entity's radio emitter a category-8 kind-2 message (or the SharedBy10 path 40AA/CCF4 use); 172 calls, mostly on mission vehicles at setup; CCF4 (same path) is what vehicleracing calls when the station is \"off\" | third blind reading agrees: _TURN_ENTITY_RADIO_OFF"
}
```
