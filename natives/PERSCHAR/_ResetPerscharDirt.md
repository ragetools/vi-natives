---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _RESET_PERSCHAR_DIRT

```c
// 0xB97DFBC724BFCF47
void _RESET_PERSCHAR_DIRT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8F8B0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(perschar hash) -> void: 1427c96d0(hash, 0) finds the record in the persistent-character table DAT_1478aba10 (0x948 bytes), takes the default zone list (1427c2fb0) and, for each zone of the peddirt table DAT_14ab569f8 (built by 141bc7300 from \"peddirt.mountedModifier.%s\" / \"peddirt.rate.%s\"), removes the ped decals (145a585d0) and collection items (142777040) and resets the record's zone entry {-1"
}
```
