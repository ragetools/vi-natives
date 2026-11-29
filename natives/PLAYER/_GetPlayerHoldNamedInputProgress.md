---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_HOLD_NAMED_INPUT_PROGRESS

```c
// 0xEDC25D1410AB9091
float _GET_PLAYER_HOLD_NAMED_INPUT_PROGRESS(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045010A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(player action, input hash) -> float: FUN_144516fa0 resolves the action (FUN_1409e4c30), finds the input by hash in its +0xa4/+0xa8 list (FUN_1436cdc20), then reads it through FUN_145071880 control data and FUN_14501bda0/FUN_14501bc50 as _GET_PLAYER_HOLD_INPUT_PROGRESS does; the script passes \"left\" 0x6FA34840 and 0xB8CCC339 and tests > 0.4"
}
```
