---
ns: LAW
aliases: ["_GET_ESCALATION_STATE_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_EVASION_STATE_FOR_PED

```c
// 0x336FF3B161B9577A
int _GET_EVASION_STATE_FOR_PED(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85610",
 "calls": 181,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Ignores its args and returns an int at +0xb22c of the wanted manager; script compares != 1 while wanted level > 0 | third blind reading agrees: _GET_EVASION_STATE_FOR_PED"
}
```
