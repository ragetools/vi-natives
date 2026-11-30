---
ns: GRAPHICS
aliases: ["_GET_LOCAL_PLAYER_LIGHT_SLOT_SCALED"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_LIGHT_PRESET_AREA_SCALED

```c
// 0xE3CE3A8A20411C7B
BOOL _GET_LOCAL_PLAYER_LIGHT_PRESET_AREA_SCALED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFE40",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_LOCAL_PLAYER_LIGHT_PRESET_AREA_SCALED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517aa0: light preset table DAT_14a02d000+0x10 (stride 0x2C0) entry +0x2B4 byte; gamemodes multiplies the light intensity by light +0x58 * +0x5C (0x0C1B, 0xB2CA) when true before _SET_LIGHT_INTENSITY"
}
```
