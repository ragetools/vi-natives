---
ns: EVENT
aliases: ["_SET_STATIC_EVENT_FLAG"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_SUPPRESS_AMBIENT_EVENTS

```c
// 0xE2FA57BA011ABD92
void _SET_SCRIPT_SUPPRESS_AMBIENT_EVENTS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16390",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "EVENT::_SET_SCRIPT_SUPPRESS_AMBIENT_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "stores a global byte read by one engine site and reset with the event globals; arcadegamesurvivor sets 1 beside _DISABLE_SHOCKING_EVENTS(1), heist scripts set 0 at cleanup"
}
```
