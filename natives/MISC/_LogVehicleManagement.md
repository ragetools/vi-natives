---
ns: MISC
aliases: ["NETWORK_ADD_TRANSITION_EVENT"]
confidence: rage.tools exe-behaviour
---
## _LOG_VEHICLE_MANAGEMENT

```c
// 0xB3F48E673F454605
void _LOG_VEHICLE_MANAGEMENT(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14660",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "handler builds a telemetry metric (144c1e360 -> 1426332f0) whose vtable slot 3 decodes its name VEHICLE_MANAGEMENT (add 0x65-i over 19 bytes); the _LOG_ run sorts by metric name: UI_STATE < VEHICLE_MANAGEMENT < VIBE_OVER"
}
```
