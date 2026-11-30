---
ns: LAW
aliases: ["_SET_DISABLE_PLAYER_WANTED_LEVEL"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_WANTED_ACTION_IGNORED_FOR_PED

```c
// 0xC6E004E4798B2EC7
void _SET_WANTED_ACTION_IGNORED_FOR_PED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E91860",
 "calls": 65,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets bit 5 of +0x14 of the ped's law component; 65 calls set (player,1) each frame in missions to keep the player from gaining wanted (modpapi: _SET_DISABLE_PLAYER_WANTED_LEVEL, which breaks the sort order here).",
 "estimate": "PLAYER::_SET_DISABLE_PLAYER_WANTED_LEVEL",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_RAIN < SET_RANDOM_WEATHER_TYPE < SET_SNOW < SET_TIME_SCALE < SET_DISABLE_PLAYER_WANTED_LEVEL < SET_CUSTOM_LAW_DISPATCH_RESPONSE < SET_WANTED_LEVEL_DIFFICULTY_FOR_PED < SET_WANTED_LEVEL_FOR_PED < SET_WANTED_SUPPRESSED; "
}
```
