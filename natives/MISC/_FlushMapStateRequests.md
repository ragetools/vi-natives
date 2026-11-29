---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FLUSH_MAP_STATE_REQUESTS

```c
// 0xB893D960C3B34F20
void _FLUSH_MAP_STATE_REQUESTS();
```

## Research
```json
{
 "rva": "0x03C19070",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 14528fa70: pops and processes the pending list at DAT_14ab7eb18 (count 0x14ab7eb28) inside the map-state block DAT_14ab7eaf0..eb38 of _ADD_MAP_STATE_REQUEST; scripts call it immediately before _FORCE_MAP_STATE_CHANGES_THIS_FRAME, and before INSTANTLY_FILL_PED_POPULATION while faded out"
}
```
