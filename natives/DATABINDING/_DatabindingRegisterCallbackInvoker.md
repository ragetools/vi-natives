---
ns: DATABINDING
aliases: ["_SET_UI_SCRIPT_CALLBACK"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _DATABINDING_REGISTER_CALLBACK_INVOKER

```c
// 0x2FF1727E1E30FCCF
void _DATABINDING_REGISTER_CALLBACK_INVOKER(Any callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x044CCE90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Takes one script delegate and stores it in an engine table; the one script call registers the dictionary-of-delegates dispatcher during startup. Sits right after DATABINDING_READ_INT. | third blind reading agrees: _DATABINDING_REGISTER_CALLBACK_DISPATCHER"
}
```
