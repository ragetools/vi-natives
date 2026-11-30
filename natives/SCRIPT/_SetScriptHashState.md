---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_SCRIPT_HASH_STATE

```c
// 0x22975C2F98FC759A
void _SET_SCRIPT_HASH_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91220",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_SCRIPT_HASH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, byte state): inserts (state != 0) or removes the hash in hash map 147bd67d0/d8; shared.cs passes 0..3 from a per-item category switch; same module as 0x05FF605F3F8037EC's global"
}
```
