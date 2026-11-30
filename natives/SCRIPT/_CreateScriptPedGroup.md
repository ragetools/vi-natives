---
ns: SCRIPT
aliases: ["_CREATE_ENTITY_SET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_SCRIPT_PED_GROUP

```c
// 0x973D9118C2C1C3D6
Any _CREATE_SCRIPT_PED_GROUP();
```

## Return value

## Research
```json
{
 "rva": "0x03212C10",
 "calls": 17,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "No-arg lazy singleton-object getter; scripts add peds with Method_0(obj, ped) several times, then set a coords+0.09z and heading on the owner struct. Exact kind of group is a guess. | third blind reading agrees: _CREATE_SCRIPTED_PED_GROUP"
}
```
