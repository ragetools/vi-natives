---
ns: SCRIPT
aliases: ["_SET_SCRIPT_OBJECT_DATA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SERIALIZED_SCRIPT_OBJECT_DATA

```c
// 0xA639BE0BAF3CDDB1
void _SET_SERIALIZED_SCRIPT_OBJECT_DATA(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C15F70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Copies a serialized script object's byte payload (size at +8, data at +0x28) into a global singleton buffer. Sole call passes SCRIPT._SERIALIZE_SCRIPT_OBJECT(...). | third blind reading agrees: _SET_SCRIPT_SERIALIZED_OBJECT"
}
```
