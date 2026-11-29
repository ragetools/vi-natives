---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_SCRIPT_ENTITY_EVENT_HANDLER

```c
// 0xBB7010A275BFF591
void _UNREGISTER_SCRIPT_ENTITY_EVENT_HANDLER(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C17C70",
 "calls": 8,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(entity, id, System.Delegate) -> 143c21d70: event component 144e688c0, 1437d4820(comp, id, current thread +0x348, list 1, delegate) = removal from callback list 1, whose register is 0xF73E2ACAF9E7A743 (first pass _REGISTER_SCRIPT_ENTITY_EVENT_HANDLER); sorts right after _UNREGISTER_ENTITY_EVENT_HANDLER (list 0, 0x82DF) as its twin does after _REGISTER_ENTITY_EVENT_HANDLER"
}
```
