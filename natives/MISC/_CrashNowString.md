---
ns: MISC
aliases: ["VI_CRASH_NOW_STRING"]
confidence: rage.tools exe-ghidra-medium
---
## _CRASH_NOW_STRING

```c
// 0x2F379AA0F02C1306
void _CRASH_NOW_STRING(const char* message);
```

## Parameters
* **message**:

## Research
```json
{
 "rva": "0x03CCFBE0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Logs \"CrashNow: %s\\n\" to the debug print stream then executes int3; string twin of adjacent _CRASH_NOW (\"CrashNow: %d\")"
}
```
