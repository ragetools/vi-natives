---
ns: STREAMING
confidence: rage.tools exe-ghidra-consensus
---
## _START_PLAYER_TELEPORT_SWITCH

```c
// 0x0D8AD85198086247
void _START_PLAYER_TELEPORT_SWITCH(Any* switchParams);
```

## Parameters
* **switchParams**:

## Research
```json
{
 "rva": "0x04462EE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Struct {pos, destination, entity, float +0x30, flags +0x38}: refused while a switch runs, 14265b740 starts switch state 4; gamemodes fills it with the player's coords and destination; follows START_PLAYER_SWITCH | blind second reading: _START_PLAYER_SWITCH_WITH_PARAMS"
}
```
