---
ns: OBJECT
aliases: ["REGISTER_HIGH_SCORE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REGISTER_ON_ANY_DOOR_EVENT

```c
// 0xD9EA3C9383EA2D5F
void _REGISTER_ON_ANY_DOOR_EVENT(Any callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x03CD5910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Builds the same 0x18 callback record as the door callback registrations but with door = 0, appended to global list 0x147c229a0 beside the per-door lists; one call passes a delegate. | third blind reading agrees: _REGISTER_ON_ANY_DOOR_CHANGED"
}
```
