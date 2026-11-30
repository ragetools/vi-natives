---
ns: HUD
aliases: ["UNLOCK_SET_UNLOCKED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_HUD_ITEM_LABEL

```c
// 0x42233A4468AF2D55
void _UPDATE_HUD_ITEM_LABEL(const char* text, int index);
```

## Parameters
* **text**:
* **index**:

## Research
```json
{
 "rva": "0x044CBA30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Copies the string of a script object (+0x18) and posts message vtable 146197ef0 {text, index} to the deferred command queue; script wrapper checks index < item count; noun guessed | third blind reading agrees: _UPDATE_HUD_LIST_ITEM_LABEL"
}
```
