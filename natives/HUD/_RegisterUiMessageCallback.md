---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_UI_MESSAGE_CALLBACK

```c
// 0x586E9365017189CF
void _REGISTER_UI_MESSAGE_CALLBACK(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C1FE0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_145afa270(type, delegate): UI message manager FUN_141390610 -> FUN_145afa2a0 stores the delegate for a message type; scripts register types 4 and 12 once, guarded by a global (the types 0x808D and 0xDEC4 post); REGISTER_ sorts between 0x8A09 and RELEASE_/REMOVE_BLIP"
}
```
