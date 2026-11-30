---
ns: STREAMING
aliases: ["_SET_GAME_PAUSES_FOR_STREAMING"]
confidence: rage.tools estimate low
---
## _SET_ASSET_GROUP_GAMEPLAY_ENABLED

```c
// 0x576D3C5F2CD8CAE0
void _SET_ASSET_GROUP_GAMEPLAY_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462080",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_ASSET_GROUP_GAMEPLAY_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Adds or removes the refcounted switchable streaming group at 1478b27e0 (hash 0xDB437AC6) through 145e51cd0, checking its current state 1458e78c0; gamemodes drives it from mask bit 2; group noun guessed"
}
```
