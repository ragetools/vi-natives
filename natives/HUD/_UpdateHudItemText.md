---
ns: HUD
aliases: ["UNREGISTER_SCRIPT_EVENT_HANDLER"]
confidence: rage.tools exe-ghidra-consensus
---
## _UPDATE_HUD_ITEM_TEXT

```c
// 0x0F8F552D681885A3
void _UPDATE_HUD_ITEM_TEXT(const char* text, int index);
```

## Parameters
* **text**:
* **index**:

## Research
```json
{
 "rva": "0x044CBB30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Twin of 0x4223 with message vtable 146197eb0 {copied string, index} on the deferred queue; same script item-list wrapper with index check; noun guessed | blind second reading: _UPDATE_LIST_ITEM_TEXT"
}
```
