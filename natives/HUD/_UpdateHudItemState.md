---
ns: HUD
aliases: ["UNLOCK_SET_VISIBLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_HUD_ITEM_STATE

```c
// 0x9D63480FCE794239
void _UPDATE_HUD_ITEM_STATE(BOOL toggle, int index);
```

## Parameters
* **toggle**:
* **index**:

## Research
```json
{
 "rva": "0x044CBAE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Posts message vtable 146197f30 {index, bool} to the same deferred queue as 0x4223/0x0F8F; script wrapper validates index < item count; noun guessed | third blind reading agrees: _UPDATE_HUD_LIST_ITEM_STATE"
}
```
