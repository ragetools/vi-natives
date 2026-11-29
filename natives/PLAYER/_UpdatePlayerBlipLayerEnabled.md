---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UPDATE_PLAYER_BLIP_LAYER_ENABLED

```c
// 0x81B7D300CAD6E34D
void _UPDATE_PLAYER_BLIP_LAYER_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450ACD0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UPDATE_PLAYER_BLIP_LAYER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int layer 0/1, bool) -> FUN_14450cd20: local player-info +0x1090 object (the blip owner of 0x6FB9/0xA39F); layer 1 sets byte +0x10 bit 2 = !bool, layer 0 bit 1 = !bool (FUN_142828eb0/e70 under lock +0xd48); dronerace passes (0,1) at start and (0,0) at the end; the handler sits after UPDATE_PLAYER_TELEPORT in an unordered stretch, so the bracket is weak"
}
```
