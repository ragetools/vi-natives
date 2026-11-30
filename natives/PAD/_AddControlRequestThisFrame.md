---
ns: PAD
aliases: ["_ADD_GAMEPLAY_PRESET_REQUEST_THIS_FRAME"]
confidence: rage.tools estimate low
---
## _ADD_CONTROL_REQUEST_THIS_FRAME

```c
// 0x57C08508BA6108A5
int _ADD_CONTROL_REQUEST_THIS_FRAME(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC60C0",
 "calls": 2317,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PAD::_ADD_CONTROL_REQUEST_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1419cfa60(out,1,hash,type 0,layer) under the input registry lock 0x14ab77b98 adds an input preset request; same path as 0xFCF5 with type 0; 2317 calls, result never kept, so read as the per-frame variant"
}
```
