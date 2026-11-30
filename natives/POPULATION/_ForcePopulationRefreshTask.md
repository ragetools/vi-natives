---
ns: POPULATION
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_POPULATION_REFRESH_TASK

```c
// 0xAACEC5D9D51B3526
Any _FORCE_POPULATION_REFRESH_TASK(int flags, Any cancellationToken, int typeHandle);
```

## Parameters
* **flags**:
* **cancellationToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04A81790",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "As 0x8D38 without coordinates: 145baf100(flags & 3, {0}) started as an async job, the task returned and awaited; scripts check IsCanceled afterwards. | third blind reading agrees: _FORCE_POPULATION_REFRESH_ASYNC"
}
```
