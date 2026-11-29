---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPT_SIGNAL

```c
// 0x1E5CB67576A79F57
void _SET_SCRIPT_SIGNAL(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x029CC510",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "callee 1429ccdf0 inserts the key for hash into map DAT_147bc4d28 (grows it); 2-cell arg checked against the script heap DAT_14abce178 (delegate or payload, scripts pass default(var[2])); FUN_141932350 walks the map and invokes delegates; read by 0x53DA, cleared by 0x967A"
}
```
