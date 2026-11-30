---
ns: VEHICLE
aliases: ["_GET_TRAIN_CARRIAGE_TRAILER_NUMBER"]
confidence: rage.tools exe-behaviour-medium
---
## _COUNT_TRAIN_CARRIAGES

```c
// 0x3CED96829F482E23
int _COUNT_TRAIN_CARRIAGES(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80060",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: only for vehicle types 12..14 (+0xFA), 140a06230 walks the carriage chain from 140830a10 through record+0x28 and returns the count; called_with GET_TRAIN_CARRIAGE, SET_TRAIN_SPEED; bracket CONTROL_LANDING_GEAR.._CREATE_ANTI_GRIEF_VOLUME"
}
```
