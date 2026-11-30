---
ns: VEHICLE
aliases: ["_TRIGGER_TRAIN_WHISTLE"]
confidence: rage.tools exe-behaviour+list
---
## TRIGGER_TRAIN_WHISTLE

```c
// 0x9CA33D4D301EDD13
void TRIGGER_TRAIN_WHISTLE(Vehicle p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A964D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "144a99580 (vehicle, hash, bool, bool): only vehicle type +0xfa in 12..14 (train), takes the train's lead (1408309c0), its comp 141782080 and calls 145b11e20(comp, hash, b2, b3, 1), which gates on the two bools as the RDR2 command's p2/p3; the one call passes (train, joaat(\"passing\"), 1, 0) when the train enters a volume, a whistle sequence name hashed; TRIGGER_SCRIPT_EVENT takes event data, not a "
}
```
