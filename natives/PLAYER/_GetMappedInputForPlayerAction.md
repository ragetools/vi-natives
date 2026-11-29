---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MAPPED_INPUT_FOR_PLAYER_ACTION

```c
// 0x53D9A003883D029E
int _GET_MAPPED_INPUT_FOR_PLAYER_ACTION(int p0);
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
 "estimate": "PLAYER::_GET_MAPPED_INPUT_FOR_PLAYER_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action -> int: reads the action's input id +0x2E8 (u16) and +0x2EA (u8), FUN_140a335f0(0) control set, FUN_140bb77e0 maps them to an int; result goes straight to 0xA1607A446D5B2865; sorts GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE..GET_NUM_MODELS_IN_POPULATION_SET"
}
```
