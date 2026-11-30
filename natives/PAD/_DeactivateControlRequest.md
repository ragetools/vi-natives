---
ns: PAD
aliases: ["_DELETE_INPUT_REQUEST"]
confidence: rage.tools estimate low
---
## _DEACTIVATE_CONTROL_REQUEST

```c
// 0xB02B860C01D73770
BOOL _DEACTIVATE_CONTROL_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BC9180",
 "calls": 1107,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PAD::_DEACTIVATE_CONTROL_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(request handle from 0xFCF521ABE199E7EF(context, priority, 0)) -> bool: if the request exists (_DOES_CONTROL_REQUEST_EXIST helper) removes it from the layer's request stack 14ab78818[slot*0x60]; 1107 calls, re-created right after"
}
```
