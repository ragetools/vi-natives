---
ns: PLAYER
aliases: ["_GET_PLAYER_CHARACTER_DATA_STATE"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_FITNESS_SETTINGS

```c
// 0xA55825FFCF7E16EF
Any _GET_PLAYER_FITNESS_SETTINGS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500D40",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_FITNESS_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_140930000 returns the 0x149E24FD8 data object itself (else default 0x149E24E48) with a found flag; gamemodes copies 36 bytes from it next to GET_CLOCK_* reads in the same code that uses 0x55413AD8"
}
```
