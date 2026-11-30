---
ns: SCRIPT
aliases: ["_SET_WATCHED_SCRIPT_ITEMS_CALLBACK"]
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_EVENT_HANDLER

```c
// 0x50F5DDF10038C824
void _REGISTER_SCRIPT_EVENT_HANDLER(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x029CC570",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_SCRIPT_EVENT_HANDLER",
 "estimate_confidence": "low",
 "estimate_evidence": "stores a System.Delegate in current thread +0x4b8+0xb0; shared.cs registers func_4D1A80 (which calls 0x4566/0x5C58 per type) then NETWORK_SET_SCRIPT_READY_FOR_EVENTS"
}
```
