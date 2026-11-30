---
ns: PLAYER
confidence: rage.tools estimate low
---
## _START_PLAYER_SWITCH_SCENE

```c
// 0x0C6D702E1CFE82CE
BOOL _START_PLAYER_SWITCH_SCENE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045092D0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_START_PLAYER_SWITCH_SCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f5e0: finds a 0xa8-byte scene entry by the struct's hash f_14 or 16-byte id f_4, needs area f_18/f_1C (_GET_SCRIPT_AREA_FROM_NAME_HASH), converts the struct with flag bytes f_24..f_27 and queues it; returns true when queued. Called by switchscenes/storyhubs."
}
```
