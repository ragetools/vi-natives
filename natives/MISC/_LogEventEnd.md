---
ns: MISC
aliases: ["_0xBF64AD50A15D864B"]
confidence: rage.tools exe-ghidra-medium
---
## _LOG_EVENT_END

```c
// 0xBF64AD50A15D864B
void _LOG_EVENT_END(Any* data);
```

## Parameters
* **data**:

## Research
```json
{
 "rva": "0x04C14480",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Builds a telemetry log record from the script struct (int, two 8-byte fields, two ints) and submits it via the logger shared with _LOG_UI_STATE; sits between _LOG_CAMERA_ACTION and _LOG_EVENT_START"
}
```
