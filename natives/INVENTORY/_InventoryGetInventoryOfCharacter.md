---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_GET_INVENTORY_OF_CHARACTER

```c
// 0xE31904351FEC1B2A
int _INVENTORY_GET_INVENTORY_OF_CHARACTER(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A510",
 "calls": 71,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(characterHash) -> int: 140de04a0 scans 16-byte {hash, id} entries of the manager table (140604ec0) and returns id (+4), else -1; literals are player_lucia 0xD058819F and player_jason 0x072B3FF4; the result goes straight into inventory calls (Method_5(f_B0, id, &out))"
}
```
