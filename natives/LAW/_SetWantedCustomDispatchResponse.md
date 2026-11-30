---
ns: LAW
aliases: ["_SET_CUSTOM_LAW_DISPATCH_RESPONSE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_WANTED_CUSTOM_DISPATCH_RESPONSE

```c
// 0x668D3D67FF63065D
void _SET_WANTED_CUSTOM_DISPATCH_RESPONSE(Ped p0, Hash response, int faction);
```

## Parameters
* **p0**:
* **response**:
* **faction**:

## Research
```json
{
 "rva": "0x03E91B50",
 "calls": 252,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves the ped's law record for a faction (0 = default) and stores the response hash (+0x75) or, with a live incident, creates/clears its dispatch response (+0x2ab0); 247 calls with hashes or 0 (modpapi: _SET_CUSTOM_LAW_DISPATCH_RESPONSE).",
 "estimate": "LAW::_SET_CUSTOM_LAW_DISPATCH_RESPONSE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_RANDOM_WEATHER_TYPE < SET_SNOW < SET_TIME_SCALE < SET_DISABLE_PLAYER_WANTED_LEVEL < SET_CUSTOM_LAW_DISPATCH_RESPONSE < SET_WANTED_LEVEL_DIFFICULTY_FOR_PED < SET_WANTED_LEVEL_FOR_PED < SET_WANTED_SUPPRESSED < SET_WEATHER_SEASON_DAY; "
}
```
