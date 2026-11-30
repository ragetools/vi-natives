---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SERIALIZE_SCRIPT_OBJECT

```c
// 0xDF8574FFC713A109
Any _SERIALIZE_SCRIPT_OBJECT(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x029CC670",
 "calls": 145,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1429cc6e0 allocates a GC object (vtable 0x1463ae580, 0x100-byte buffer) and FUN_1419af300 walks the argument's object graph writing type hashes and fields 4 bytes at a time (FUN_14154db60); callers box a value then store the result (p0->f_10 = DF85(p2)) and read it back through type_000FD7DC835ED753.Method_0 as T, or pass it in object[] event args; no bracket"
}
```
