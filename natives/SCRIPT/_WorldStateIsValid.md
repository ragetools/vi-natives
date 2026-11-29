---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _WORLD_STATE_IS_VALID

```c
// 0xB10C245BE06C34AA
BOOL _WORLD_STATE_IS_VALID(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD9F60",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool: 0x143cdb070 = 0x142f6e360(hash) != 0, the lookup in map 0x14a9516a8/b0 that 0x421665A2B8669A5F, 0xAAFE785D7DF794DE and 0x79E95F6C9DC103FC (WORLD_STATE_ estimates) use; scripts test it before 0xAAFE(h, GET_HASH_OF_THIS_SCRIPT_NAME, ...) on 0x2B2AE2D7 and 0xDEA886EA; IS_VALID sorts after IS_REQUESTED_BY_SCRIPT and before the release 0x684A"
}
```
