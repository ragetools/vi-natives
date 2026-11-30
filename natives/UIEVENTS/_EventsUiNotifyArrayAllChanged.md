---
ns: UIEVENTS
aliases: ["EVENTS_UI_MESSAGE_INIT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _EVENTS_UI_NOTIFY_ARRAY_ALL_CHANGED

```c
// 0x3E9C0A165D5D2381
void _EVENTS_UI_NOTIFY_ARRAY_ALL_CHANGED(Any array);
```

## Parameters
* **array**:

## Research
```json
{
 "rva": "0x044CC720",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Reaches the same array-notify code as the EVENTS_UI_NOTIFY_ARRAY_* natives; scripts call it right after resizing a bound array (Method_28(count)) with a pointer to that array. | third blind reading agrees: _EVENTS_UI_NOTIFY_ARRAY_ALL_CHANGED"
}
```
