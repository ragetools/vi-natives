---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_TEXT_MESSAGE_SLOT_COUNT

```c
// 0x1E39988B8EE0911D
int _GET_TEXT_MESSAGE_SLOT_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3550",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: DAT_1492dfb80 +4; used only as the length of new TextMessageSaveData[] (type 0xE9D21738E920CF31, names-types) next to 0x6E4F; sorts after 0x6E4F and 0x85CF"
}
```
