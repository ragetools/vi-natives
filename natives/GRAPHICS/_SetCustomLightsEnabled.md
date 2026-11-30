---
ns: GRAPHICS
aliases: ["_SET_IS_PHOTO_LIGHTING_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_CUSTOM_LIGHTS_ENABLED

```c
// 0x6FA839AEDCE7E1F0
void _SET_CUSTOM_LIGHTS_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506540",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_CUSTOM_LIGHTS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> FUN_144512900 writes byte +0x58 of the DAT_14a02d000 script light manager whose +0x28 array holds the lights set by 0x35C7/0x96E1..0xE998; gamemodes photo camera toggles it by mode, 0 at cleanup; must sort before SET_DRIVE_ARTICULATED_JOINT"
}
```
