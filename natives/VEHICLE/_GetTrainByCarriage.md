---
ns: VEHICLE
aliases: ["_GET_TRAIN_CAR"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_TRAIN_BY_CARRIAGE

```c
// 0x5E32AF5A98E5F836
Entity _GET_TRAIN_BY_CARRIAGE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85EE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "vehicle of type 12..14, 1458dab70 follows the train component (144e2a320) link +0x28 to the front car and returns its handle; the old _GET_TRAIN_CAR sorts after GET_TRAIN_CARRIAGE (a prefix sorts after) but this handler sits before it"
}
```
