---
ns: STREAMING
confidence: rage.tools estimate low
---
## _START_PLAYER_TELEPORT_SWITCH

```c
// 0x0D8AD85198086247
void _START_PLAYER_TELEPORT_SWITCH(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462EE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_START_PLAYER_TELEPORT_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&{pos, destination, entity, float +0x30, flags +0x38}): refused while switching, 14265b740 sets switch state 4; gamemodes fills it with the player's coords, model, outside flag and destination; position switch whose target 0xD152/0x2889 update; must sort after START_PLAYER_SWITCH, words invented"
}
```
