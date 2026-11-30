---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _IS_INSTANCE_VALID

```c
// 0x7C9005E835A5EA6D
BOOL _IS_INSTANCE_VALID(int handle);
```

## Parameters
* **handle**:

## Return value

## Research
```json
{
 "rva": "0x04A88F70",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "int handle -> pool DAT_14a922ec8 (index >> 8, generation byte) live check; same subsystem as the GUID map; scripts drop a cached handle when false | blind second reading: _IS_INSTANCE_HANDLE_VALID"
}
```
