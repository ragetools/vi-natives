---
ns: AUDIO
aliases: ["_TUNE_PLAYER_STATION_EMITTER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TURN_PLAYER_RADIO_ON

```c
// 0x5F757FE3CEA9DC72
BOOL _TURN_PLAYER_RADIO_ON(BOOL toggle);
```

## Parameters
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BFA6D0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(bool) -> bool: same station as CCF4, then applies a category-8 settings block through 1414e4fc0 (the emitter path 31B0 takes); vehicleracing calls it (0) when the chosen station is not \"off\" | third blind reading agrees: _TURN_PLAYER_VEHICLE_RADIO_ON"
}
```
