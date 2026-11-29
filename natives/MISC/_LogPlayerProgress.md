---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _LOG_PLAYER_PROGRESS

```c
// 0xB91544EC9476D61C
void _LOG_PLAYER_PROGRESS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C145C0",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "handler builds a telemetry metric (1459aa750 -> 1459aa7b0) whose vtable slot 3 decodes its name PLAYER_PROGRESS (xor with i-0x87 over 16 bytes); the _LOG_ run 0x4c14430..0x4c146b0 sorts by metric name: MICROGAME_OVER < PLAYER_PROGRESS < UI_STATE"
}
```
