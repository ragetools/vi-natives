---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_SCRIPT_TIMER

```c
// 0x7F60561B4C0BEB25
unsigned int _REGISTER_SCRIPT_TIMER(int p0, Any p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8ED90",
 "calls": 7074,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(time type, delegate, delay, flags) -> id: FUN_1405f2e60 adds to the thread's +0x428 timer list a callback due at now(type) + delay (types 7 and 8 divide by 1000); 7074 calls like (1, new Delegate(obj, func), 5000, 0) keep the id that 0x6E17 cancels; the verb is fixed by the bracket (PIN_INTERIOR_IN_MEMORY .. 0x8D7F's RELEASE)"
}
```
