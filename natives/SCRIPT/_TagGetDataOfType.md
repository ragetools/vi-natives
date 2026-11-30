---
ns: SCRIPT
aliases: ["_SYNC_GET_COMPONENT_OF_TYPE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_DATA_OF_TYPE

```c
// 0xE39FA1BCB7FD8F66
BOOL _TAG_GET_DATA_OF_TYPE(int tag, Hash type, Any* out_data);
```

## Parameters
* **tag**:
* **type**:
* **out_data**:

## Return value

## Research
```json
{
 "rva": "0x044653D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Generic typed lookup: tag entry id plus a runtime type handle, writes the object out; engine funcs shared with tag registry and script signal natives; called in a generic helper. | third blind reading agrees: _TAG_GET_DATA_OF_TYPE"
}
```
