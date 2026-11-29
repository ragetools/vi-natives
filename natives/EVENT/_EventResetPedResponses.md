---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_RESET_PED_RESPONSES

```c
// 0xC3552586DCA41B1C
void _EVENT_RESET_PED_RESPONSES(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C08690",
 "calls": 633,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "same bracket; ped -> FUN_141a3e770 releases the ped's component in slot 0x3f through the pool vtable +0x10, the component whose +0xe0 response mask 29EE writes; called beside SET_BLOCKING_OF_NON_TEMPORARY_EVENTS"
}
```
