---
ns: GRAPHICS
aliases: ["_MODIFY_RACE_CHECKPOINT_IN_SLOT"]
confidence: rage.tools exe-ghidra-consensus
---
## _MODIFY_MARKER

```c
// 0xF328ABEBE20D5E19
BOOL _MODIFY_MARKER(int marker, Any* data);
```

## Parameters
* **marker**:
* **data**:

## Return value

## Research
```json
{
 "rva": "0x03C0F750",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "accepts a boxed script value of four type hashes and forwards its int field to 142d0f010 for the handle, returns TRUE when the type is known; scripts pass the handle from _CREATE_MARKER and box<type_6591D42C>{1|2} | blind second reading: _MODIFY_MARKER"
}
```
