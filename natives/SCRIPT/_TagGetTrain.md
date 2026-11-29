---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_TRAIN

```c
// 0x5A9ADD7EA74AAD19
Entity _TAG_GET_TRAIN(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467A60",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(tag) -> 2-cell entity: 1444720f0 -> 142a06110 -> JMP 142a06100 = MOV R9D,0x3C8E7B9D (joaat train); JMP 140c14570 typed getter; callers GET_TRAIN_CARRIAGE, SET_TRAIN_SPEED, _SET_TRAIN_STOPS_FOR_STATIONS; TRAIN < TRANSFORM fits shipped _TAG_GET_TRANSFORM two handlers later"
}
```
