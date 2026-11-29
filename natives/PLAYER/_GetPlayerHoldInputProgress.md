---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_HOLD_INPUT_PROGRESS

```c
// 0xADD262B0CC2E22FE
float _GET_PLAYER_HOLD_INPUT_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501040",
 "calls": 40,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "player action -> float: needs input id +0x2E8 and +0x2EA non-zero, FUN_145071880 control data, FUN_14501bda0/14501bc50/14501bc80 read the hold progress of that input, else 0.0; call sites check _GET_HAS_INTERACTION_BEEN_COMPLETED and _UI_PROMPT_HAS_HOLD_MODE_COMPLETED nearby; sorts GET_PLAYER_GROUP..GET_PLAYER_ID_FROM_PED"
}
```
