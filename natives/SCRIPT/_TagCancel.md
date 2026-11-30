---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_CANCEL

```c
// 0x31D7A1B3F5B2A613
void _TAG_CANCEL(Hash tag);
```

## Parameters
* **tag**:

## Research
```json
{
 "rva": "0x04465D90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "144479260 -> 1429ee840 resolves (tag, current script) to the record id and calls 14299ac40(mgr, id, 0): in state 2 cancels the pending request, otherwise releases. Called in the else branch of a dismiss (0xC181). | third blind reading agrees: _TAG_CANCEL_REQUEST"
}
```
