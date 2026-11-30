---
ns: OBJECT
aliases: ["STOP_ARCADE_CAM"]
confidence: rage.tools estimate low
---
## _UNREGISTER_DOOR_CREATED_HANDLER

```c
// 0xF003D3B9496D287E
void _UNREGISTER_DOOR_CREATED_HANDLER();
```

## Research
```json
{
 "rva": "0x03CD9C80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "OBJECT::_UNREGISTER_DOOR_CREATED_HANDLER",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdb3d0 removes every entry of this script from handler list 0x147c229a0 (same 0x18-byte entries and helpers as the door handler lists d0/e0 of _UNREGISTER_DOOR_*_HANDLER), no door argument; exact event unknown"
}
```
