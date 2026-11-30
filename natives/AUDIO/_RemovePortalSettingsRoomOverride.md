---
ns: AUDIO
aliases: ["_REMOVE_OVERRIDE_AUDIO_GAME_OBJECT"]
confidence: rage.tools estimate low
---
## _REMOVE_PORTAL_SETTINGS_ROOM_OVERRIDE

```c
// 0xA6F645B457C34993
void _REMOVE_PORTAL_SETTINGS_ROOM_OVERRIDE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7F90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_REMOVE_PORTAL_SETTINGS_ROOM_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the second hash as audio game object type 0x96 and removes the first hash's entry from map 149e57650, the map REMOVE/SET_PORTAL_SETTINGS_OVERRIDE use; one call before a door cleanup; 'room' guessed"
}
```
