---
ns: PLAYER
aliases: ["_GET_MAPPED_INPUT_FOR_PLAYER_ACTION"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INPUT_FOR_INTERACTION

```c
// 0x53D9A003883D029E
int _GET_LOCAL_PLAYER_INPUT_FOR_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFCC0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INPUT_FOR_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517c10: current player action (FUN_1409e4c30, type 0xD5CBB7E8) input id +0x2E8/+0x2EA mapped through the control set (FUN_140bb77e0 -> +0x128); scripts pass the result straight to 0xA1607A446D5B2865"
}
```
