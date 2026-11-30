---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_INIT

```c
// 0xDC67136955DC0E13
void _TAG_INIT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04467D60",
 "calls": 533,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Stub: handler takes the script lock and does nothing (stripped command). Called once per script with p0.f_10 at start; name only from the sort window. | blind second reading: _TAG_INIT_LIST"
}
```
