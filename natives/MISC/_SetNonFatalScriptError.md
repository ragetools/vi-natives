---
ns: MISC
aliases: ["_SET_MINIMAP_GAME_EVENT"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_NON_FATAL_SCRIPT_ERROR

```c
// 0x5A802FD298FC7A2C
void _SET_NON_FATAL_SCRIPT_ERROR(Hash eventType, Hash code, int p2, int p3);
```

## Parameters
* **eventType**:
* **code**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C2770",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Builds a telemetry event (vtable 146203a50, fields +0x40..+0x50 plus player id) and posts it through the _LOG_UI_STATE path; scripts call it with Hash(\"crash\") and the crash code when the tunable says not to really _CRASH_NOW | blind second reading: _SET_NON_FATAL_ERROR_EVENT"
}
```
