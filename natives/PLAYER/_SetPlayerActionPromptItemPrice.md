---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_ITEM_PRICE

```c
// 0xFFF1E79D2F051FFC
void _SET_PLAYER_ACTION_PROMPT_ITEM_PRICE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045075F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_ITEM_PRICE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14186a4f0 queues command 0x146625ba0 {float} on the class-0xD5CBB7E8 action; storyhubs passes a script-computed value after _REQUEST_INTERACTION_PRIORITY; noun a guess"
}
```
