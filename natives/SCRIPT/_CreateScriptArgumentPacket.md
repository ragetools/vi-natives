---
ns: SCRIPT
aliases: ["_CREATE_SCRIPT_THREAD_CONTEXT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_SCRIPT_ARGUMENT_PACKET

```c
// 0x584E70EE794A16F5
Any _CREATE_SCRIPT_ARGUMENT_PACKET(Any* args, BOOL flag, Hash program_hash);
```

## Parameters
* **args**:
* **flag**:
* **program_hash**:

## Return value

## Research
```json
{
 "rva": "0x029CC220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Pops a pooled script object and initialises it from an object array, a flag and a hash (type 4 when hash==Hash('program'), else 3); shares the pop-signal pool path. Callers pass an object[] built from a program struct. | third blind reading agrees: _CREATE_SCRIPT_ARGUMENT_LIST"
}
```
