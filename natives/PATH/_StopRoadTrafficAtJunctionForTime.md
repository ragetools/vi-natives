---
ns: PATH
aliases: ["_STOP_RECORD_AFTER_TIME"]
confidence: rage.tools estimate low
---
## _STOP_ROAD_TRAFFIC_AT_JUNCTION_FOR_TIME

```c
// 0x376812AF05A97A81
BOOL _STOP_ROAD_TRAFFIC_AT_JUNCTION_FOR_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04464EB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PATH::_STOP_ROAD_TRAFFIC_AT_JUNCTION_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, ms) -> bool: 14447bd40 finds a record by id (the lookup 11 natives share), sets +0xc30=1, +0xc33=1, +0xc38=ms, +0xc3c=now; returns false for id 0 or no record; robbergetvehicle passes an id from 0x59B3 and 20000"
}
```
