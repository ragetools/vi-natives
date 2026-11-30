---
ns: PED
aliases: ["_UNLOAD_ALL_PENDING_REQUESTS"]
confidence: rage.tools estimate low
---
## _UNDO_ALL_PED_GROUP_LINKS

```c
// 0xA47B83E466CA7A14
void _UNDO_ALL_PED_GROUP_LINKS();
```

## Research
```json
{
 "rva": "0x03CD9A00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PED::_UNDO_ALL_PED_GROUP_LINKS",
 "estimate_confidence": "low",
 "estimate_evidence": "(): 0x143cdb770 zeroes 0x1492e1dbc/0x1492e1db8 and frees array 0x1492e1dc0, the sibling array of A69C in the same module; always called right after A69C. Noun is a guess."
}
```
