---
ns: VEHICLE
aliases: ["_SET_TRAIN_LEAVE_STATION"]
confidence: rage.tools exe-behaviour-medium
---
## _TRAIN_LEAVE_STATION

```c
// 0x88B978908781BCB8
void _TRAIN_LEAVE_STATION(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A962D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> 144a997f0: train only (+0xFA 12..14), driver task +0xd0&0x7ff == 0x205 -> 144a19940 sets bit 2 of task +0x545 when its state bits (+0xd0 & 0x1fc0000) == 0x140000; robberboatchase calls it right after _SET_TRAIN_STOPS_FOR_STATIONS; RDR2 SET_TRAIN_LEAVE_STATION does this but sorts in S, so the GTA VI name is a T one"
}
```
