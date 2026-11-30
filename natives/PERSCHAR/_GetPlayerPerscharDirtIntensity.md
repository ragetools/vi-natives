---
ns: PERSCHAR
aliases: ["_GET_PLAYER_CHARACTER_MODEL_SCALE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PLAYER_PERSCHAR_DIRT_INTENSITY

```c
// 0xD3772573BB676DDD
float _GET_PLAYER_PERSCHAR_DIRT_INTENSITY(int perscharHash);
```

## Parameters
* **perscharHash**:

## Return value

## Research
```json
{
 "rva": "0x03E86DA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "perschar hash -> ped (dirt shared helper) -> appearance float +0xa4, default 1.0; scripts compare <1.0 then _RESET_PERSCHAR_DIRT, or subtract 0.01 and _SET_PERSCHAR_DIRT_INTENSITY. Window after GET_PLAYER_DISMOUNT_TIMESTAMP forces the PLAYER prefix.",
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_MODEL_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1427ca320: character hash -> ped (145168730), appearance component 7 (1450a16e0) layers present -> archetype info 144e586e0 +0xa4 float, default 145fc6ed8"
}
```
