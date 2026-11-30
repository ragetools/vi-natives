---
ns: PERSCHAR
aliases: ["_RESET_PERSCHAR_IN_SCRIPT_AREA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_PERSCHAR_GROUP

```c
// 0xF7502F4A60B3D0A0
void _RESET_PERSCHAR_GROUP(Hash groupHash);
```

## Parameters
* **groupHash**:

## Research
```json
{
 "rva": "0x04BD52D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Looks up a hash-keyed list (ushort count of 4-byte handles) and runs the same per-perschar routine on each; called with a literal group hash. | third blind reading agrees: _RESET_PERSCHAR_GROUP"
}
```
