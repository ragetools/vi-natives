---
ns: STREAMING
confidence: rage.tools exe-ghidra-consensus-3
---
## _REGISTER_MODELS_LOADED_CALLBACK

```c
// 0x0E65466DBDACA6B2
void _REGISTER_MODELS_LOADED_CALLBACK(Any callback, Any models, int flags);
```

## Parameters
* **callback**:
* **models**:
* **flags**:

## Research
```json
{
 "rva": "0x04460C70",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Copies an ArchetypeHashString array into a request object tied to the script delegate and submits it (14552b5f0); scripts pass GET_ENTITY_MODEL values and a callback | third blind reading agrees: _REGISTER_MODELS_LOADED_CALLBACK"
}
```
